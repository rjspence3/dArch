import time
import httpx
import logging
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)
from typing import Optional

logger = logging.getLogger(__name__)

class RateLimitExceeded(Exception):
    def __init__(self, reset_time: int):
        self.reset_time = reset_time
        super().__init__(f"Rate limit exceeded. Reset at {reset_time}")

class RateLimitHandler:
    def __init__(self, rate_limit_buffer: int = 100):
        self.rate_limit_buffer = rate_limit_buffer
    
    def check_rate_limit(self, response: httpx.Response):
        # GitHub headers
        # X-RateLimit-Limit: The maximum number of requests you're permitted to make per hour.
        # X-RateLimit-Remaining: The number of requests remaining in the current rate limit window.
        # X-RateLimit-Reset: The time at which the current rate limit window resets in UTC epoch seconds.
        
        remaining = response.headers.get("X-RateLimit-Remaining")
        reset_time = response.headers.get("X-RateLimit-Reset")
        
        if remaining is None or reset_time is None:
            # Not a rate limited response or different API?
            return

        remaining_int = int(remaining)
        reset_time_int = int(reset_time)
        
        if remaining_int < self.rate_limit_buffer:
            logger.warning(f"Approaching rate limit: {remaining_int} remaining. Waiting until {reset_time_int}")
            now = time.time()
            wait_seconds = max(0, reset_time_int - now) + 1 # +1 buffer
            
            # If wait is too long, we might want to just raise exception
            # For now, we raise Exception which will trigger tenacity or custom handling
            raise RateLimitExceeded(reset_time_int)

