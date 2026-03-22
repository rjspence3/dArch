import logging
import json
from datetime import datetime, timezone
from typing import List, Optional, Any
from darch.github.client import GitHubClient
from darch.storage.db import Database
from darch.config import load_config

logger = logging.getLogger(__name__)

class RepositoryFetcher:
    def __init__(self, db: Database, client: Optional[GitHubClient] = None):
        self.db = db
        self.client = client or GitHubClient()
        self.config = load_config()

    def fetch_repo_metadata(self, repo_id: str):
        """Fetch and store repository metadata."""
        logger.info(f"Fetching metadata for {repo_id}")
        data = self.client.get(f"https://api.github.com/repos/{repo_id}")
        
        with self.db.get_connection() as conn:
            conn.execute(
                """
                INSERT INTO repositories (id, owner, name, default_branch)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    default_branch = excluded.default_branch,
                    fetched_at = CURRENT_TIMESTAMP
                """,
                (data["full_name"], data["owner"]["login"], data["name"], data["default_branch"])
            )

    def fetch_prs(self, repo_id: str, state: str = "closed", since: Optional[str] = None):
        """Fetch Pull Requests and store them."""
        logger.info(f"Fetching PRs for {repo_id} (state={state})")
        
        url = f"https://api.github.com/repos/{repo_id}/pulls"
        params = {
            "state": state,
            "sort": "updated",
            "direction": "desc"
        }
        
        fetched_count = 0
        since_date = None
        if since:
            since_date = datetime.fromisoformat(since)
            if since_date.tzinfo is None:
                since_date = since_date.replace(tzinfo=timezone.utc)

        for pr_data in self.client.get_paginated(url, params):
            updated_at = datetime.fromisoformat(pr_data["updated_at"].replace("Z", "+00:00"))
            
            if since_date and updated_at < since_date:
                logger.info(f"Reached cut-off date {since_date}. Stopping PR fetch.")
                break
                
            self._store_pr(repo_id, pr_data)
            self._fetch_and_store_comments(repo_id, pr_data["number"])
            fetched_count += 1
            
        logger.info(f"Fetched {fetched_count} PRs for {repo_id}")
        
        # Update counts
        with self.db.get_connection() as conn:
            conn.execute(
                "UPDATE repositories SET pr_count = (SELECT COUNT(*) FROM pull_requests WHERE repo_id = ?) WHERE id = ?",
                (repo_id, repo_id)
            )

    def _store_pr(self, repo_id: str, data: dict):
        is_revert = data["title"].startswith("Revert")
        with self.db.get_connection() as conn:
            conn.execute(
                """
                INSERT INTO pull_requests (
                    repo_id, number, title, body, state, 
                    created_at, closed_at, merged_at, 
                    merged_by, closed_by, author, labels, raw_json,
                    was_reverted
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(repo_id, number) DO UPDATE SET
                    title = excluded.title,
                    body = excluded.body,
                    state = excluded.state,
                    closed_at = excluded.closed_at,
                    merged_at = excluded.merged_at,
                    raw_json = excluded.raw_json,
                    fetched_at = CURRENT_TIMESTAMP,
                    was_reverted = excluded.was_reverted
                """,
                (
                    repo_id,
                    data["number"],
                    data["title"],
                    data.get("body", ""),
                    data["state"],
                    data.get("created_at"), # Keep ISO string or parse? SQLite stores text. ISO is fine.
                    data.get("closed_at"),
                    data.get("merged_at"),
                    data.get("merged_by", {}).get("login") if data.get("merged_by") else None,
                    None, # closed_by not in PR object usually, only in Issue Event or fetched separately. MVP skip.
                    data["user"]["login"],
                    json.dumps([l["name"] for l in data.get("labels", [])]),
                    json.dumps(data),
                    is_revert
                )
            )

    def _fetch_and_store_comments(self, repo_id: str, pr_number: int):
        # 1. Review Comments
        url = f"https://api.github.com/repos/{repo_id}/pulls/{pr_number}/comments"
        for comment in self.client.get_paginated(url):
            self._store_comment(repo_id, pr_number, comment, is_review=True)
            
        # 2. Issue Comments (General discussion)
        url = f"https://api.github.com/repos/{repo_id}/issues/{pr_number}/comments"
        for comment in self.client.get_paginated(url):
            self._store_comment(repo_id, pr_number, comment, is_review=False)

    def _store_comment(self, repo_id: str, pr_number: int, data: dict, is_review: bool):
        # Get PR ID first
        with self.db.get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT id FROM pull_requests WHERE repo_id = ? AND number = ?", (repo_id, pr_number))
            row = cur.fetchone()
            if not row:
                logger.error(f"PR {repo_id}#{pr_number} not found when storing comment")
                return
            pr_id = row[0]
            
            conn.execute(
                """
                INSERT INTO pr_comments (
                    pr_id, comment_id, author, body, created_at, is_review_comment, in_reply_to
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(pr_id, comment_id) DO NOTHING
                """,
                (
                    pr_id,
                    data["id"],
                    data.get("user", {}).get("login") if data.get("user") else "ghost",
                    data.get("body", ""),
                    data["created_at"],
                    is_review,
                    data.get("in_reply_to_id")
                )
            )

    def fetch_issues(self, repo_id: str, labels: List[str]):
        """Fetch Issues with specific labels."""
        if not labels:
            return

        logger.info(f"Fetching issues for {repo_id} with labels: {labels}")
        labels_str = ",".join(labels)
        
        url = f"https://api.github.com/repos/{repo_id}/issues"
        params = {
            "state": "closed",
            "labels": labels_str,
            "sort": "updated",
            "direction": "desc"
        }
        
        # ... Similar loop to PRs ...
        # For MVP, maybe PRs are enough or implement basic version
        pass # To be implemented if priorities allow
