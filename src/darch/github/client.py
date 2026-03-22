import os
import httpx
import time
import logging
from typing import Generator, Optional, Any, Dict
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
    RetryError
)
from darch.config import load_config
from darch.github.rate_limiter import RateLimitHandler, RateLimitExceeded

logger = logging.getLogger(__name__)

class GitHubClient:
    def __init__(self, token: Optional[str] = None):
        self.config = load_config()
        self.token = token or os.environ.get("GITHUB_TOKEN")
        if not self.token:
            raise ValueError("GITHUB_TOKEN environment variable is not set")
            
        self.client = httpx.Client(
            headers={
                "Authorization": f"token {self.token}",
                "Accept": "application/vnd.github.v3+json",
                "User-Agent": "dArch-Decision-Archaeology"
            },
            timeout=self.config.github.timeout,
            follow_redirects=True
        )
        self.rate_limiter = RateLimitHandler(self.config.github.rate_limit_buffer)

    @retry(
        stop=stop_after_attempt(3), # We could inject from self.config.github.retry_attempts but strict typing in decorator is tricky
        wait=wait_exponential(multiplier=2, min=1, max=60),
        retry=retry_if_exception_type((httpx.HTTPStatusError, httpx.TimeoutException, httpx.ConnectError))
    )
    def _execute_request(self, method: str, url: str, params: Optional[Dict] = None) -> httpx.Response:
        """Execute HTTP request with retry logic and rate limit checking."""
        try:
            response = self.client.request(method, url, params=params)
            
            # Rate limit check (optimistic)
            if response.status_code != 404:
                self.rate_limiter.check_rate_limit(response)
            
            if response.status_code == 403 and "rate limit" in response.text.lower():
                 # Double check if we missed the exception in check_rate_limit
                 self.rate_limiter.check_rate_limit(response)

            response.raise_for_status()
            return response
            
        except RateLimitExceeded as e:
            # We caught a rate limit exception.
            # We must wait and then retry.
            # Tenacity retry logic doesn't handle sleep time for RL specifically unless we customize `wait`.
            # Simpler to handle sleep here and recurse (or retry via exception if configured).
            
            logger.warning(f"Rate limit hit. Sleeping for {e.reset_time - time.time():.1f}s")
            wait_time = max(1, e.reset_time - time.time())
            time.sleep(wait_time + 1)
            # Recursion is dangerous if infinite, but RateLimitHandler guarantees reset_time is in future.
            return self._execute_request(method, url, params)

    def get(self, url: str, params: Optional[Dict] = None) -> Any:
        response = self._execute_request("GET", url, params)
        return response.json()

    def get_paginated(self, url: str, params: Optional[Dict] = None) -> Generator[Dict, None, None]:
        """Yield items from paginated endpoint."""
        params = params or {}
        params["per_page"] = self.config.github.per_page
        
        next_url = url
        # If next_url is full URL, we shouldn't pass params again if they are encoded.
        # But for the first one, we combine them.
        current_params = params
        
        while next_url:
            response = self._execute_request("GET", next_url, params=current_params)
            data = response.json()
            
            # Handle search API vs list API
            items = data.get("items", []) if isinstance(data, dict) and "items" in data else data
            if not isinstance(items, list):
                # Edge case or error
                logger.error(f"Unexpected response format from {next_url}: {type(data)}")
                return

            for item in items:
                yield item
            
            # Pagination
            links = response.headers.get("Link")
            next_url = None
            current_params = None # Future URLs have params encoded
            
            if links:
                for link in links.split(","):
                    # <url>; rel="next"
                    parts = link.split(";")
                    if len(parts) >= 2 and 'rel="next"' in parts[1]:
                        next_url = parts[0].strip(" <>")
                        break
