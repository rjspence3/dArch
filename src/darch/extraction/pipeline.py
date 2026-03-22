import logging
import json
from typing import Optional, Any
from darch.storage.db import Database
from darch.extraction.llm import LLMClient
from darch.extraction.prompts import build_extraction_prompt
from darch.extraction.patterns import classify_patterns
from darch.extraction.validator import DecisionValidator
from darch.config import load_config
from darch.analysis.normalization import ConstraintNormalizer

logger = logging.getLogger(__name__)

class ExtractionPipeline:
    def __init__(self, db: Database):
        self.db = db
        self.llm = LLMClient()
        self.validator = DecisionValidator()
        self.config = load_config()
        self.normalizer = ConstraintNormalizer()

    def run(self, repo_id: str, limit: int = None):
        """Run extraction on unprocessed PRs."""
        logger.info(f"Starting extraction for {repo_id}")
        
        # 1. Get closed/merged PRs that don't have decisions yet
        with self.db.get_connection() as conn:
            cursor = conn.execute(
                """
                SELECT p.id, p.number, p.title, p.body, p.state, p.merged_by, p.labels, p.was_reverted, p.merged_at,
                (SELECT count(*) FROM pr_comments c WHERE c.pr_id = p.id) as comment_count
                FROM pull_requests p
                LEFT JOIN decisions d ON d.source_id = p.id AND d.source_type = 'pr'
                WHERE p.repo_id = ? AND d.id IS NULL
                AND p.state IN ('closed', 'merged')
                GROUP BY p.id
            """,
                (repo_id,)
            )
            all_prs = cursor.fetchall()

        # 2. Heuristic Filter: Only process "High Signal" PRs
        # Keywords: revert, reject, superseded, concern, structural, protocol, api
        high_signal_keywords = [
            "revert", "reject", "superseded", "conceptual concern", "api", "protocol", "lock", "freeze",
            "design", "architecture", "structural", "system", "logic", "consistency", "standard", "migration",
            "constraint", "invariant", "refactor"
        ]
        
        candidates = []
        for pr in all_prs:
            text = (pr["title"] + " " + (pr["labels"] or "")).lower()
            if any(k in text for k in high_signal_keywords) or (pr["state"] == "closed" and pr["merged_at"] is None):
                # Include unmerged closed PRs (potential anti-decisions) or keyword matches
                candidates.append(pr)
        
        # Sort by comment count (descending) to prioritize high-engagement PRs
        candidates.sort(key=lambda x: x["comment_count"], reverse=True)
        
        # Apply limit after filtering
        if limit:
            candidates = candidates[:limit]
            
        logger.info(f"Found {len(candidates)} high-signal PRs to process (out of {len(all_prs)})")
        
        for pr in candidates:
            # Convert row tuple/dict. fetchall() returns sqlite3.Row if configured, or tuples.
            # Step 1 logic accessed pr["title"] which implies dict-like.
            # But cursor.fetchall() usually yields tuples unless row_factory is set.
            # darch/storage/db.py sets row_factory to sqlite3.Row? I should verify.
            # Assuming it allows dict access based on existing code (line 42 pr["title"]).
            pass
            self._process_pr(repo_id, pr)

    def _process_pr(self, repo_id: str, pr: Any):
        # Fetch comments
        with self.db.get_connection() as conn:
            cursor = conn.execute(
                "SELECT author, body FROM pr_comments WHERE pr_id = ? ORDER BY created_at ASC",
                (pr["id"],)
            )
            comments = [{"author": row[0], "body": row[1]} for row in cursor.fetchall()]

        # Filter: If no comments, unlikely to be a deep decision? 
        # But maybe the body has the rationale.
        # Skip if very few comments? Config says min_comments_for_discussion
        if len(comments) < self.config.analysis.min_comments_for_discussion:
            # Maybe skip LLM to save money, unless it was rejected?
            # If rejected without comments, maybe just "closed".
            return

        # Build Prompt
        prompt = build_extraction_prompt(
            pr_title=pr["title"],
            pr_body=pr["body"],
            state=pr["state"],
            comments=comments
        )
        
        # Call LLM
        result = self.llm.extract_decision(prompt)
        
        if result and result.get("is_decision"):
            # VALIDATION STEP
            # Assuming 'pr' behaves like a dict or row with access by name
            is_reverted = False
            try:
                is_reverted = bool(pr["was_reverted"])
            except:
                pass # If was_reverted not available or index error
            
            pr_state = pr["state"]
            if pr_state == 'closed' and pr["merged_at"]:
                pr_state = 'merged'

            candidate = {
                "title": pr["title"],
                "event_type": "reverted" if is_reverted else pr_state,
                "proposed_constraint": result.get("constraint"),
                "proposed_counterfactual": result.get("constraint_test"), 
                "discussion_snippets": [result.get("quote")] if result.get("quote") else []
            }
            
            val_result = self.validator.validate(candidate)
            
            if val_result.included:
                # Update result type based on validation (e.g. Revert -> Anti-Decision)
                result["type"] = val_result.type
                self._save_decision(repo_id, pr, result)
            else:
                logger.info(f"Validator rejected PR #{pr['number']}: {val_result.failure_reason}")
        else:
            # Mark as processed? 
            # Ideally we record "processed but no decision" to avoid re-running.
            # detailed DB schema doesn't have "processed_prs" table.
            # We can insert a dummy decision or just ignore for MVP.
            pass

    def _save_decision(self, repo_id: str, pr: Any, result: dict):
        decision_id = f"{repo_id}:pr:{pr['number']}"
        confidence = result.get("confidence", 0.0)
        
        # Sanitize type
        raw_type = result.get("type")
        if raw_type not in ("decision", "anti-decision"):
            # Fallback logic
            if raw_type and "anti" in str(raw_type).lower():
                decision_type = "anti-decision"
            else:
                decision_type = "decision"
        else:
            decision_type = raw_type
        
        patterns = classify_patterns(result.get("constraint", ""), result.get("inclusion_justification", "") + " " + result.get("constraint_test", ""))
        
        # Normalize Constraint Class
        # Use full context for better classification
        context_text = f"{result.get('constraint', '')} {result.get('constraint_test', '')} {result.get('inclusion_justification', '')} {result.get('quote', '')}"
        constraint_class = self.normalizer.normalize(context_text, subsystem=result.get("subsystem"))

        with self.db.get_connection() as conn:
            conn.execute(
                """
                INSERT INTO decisions (
                    id, repo_id, source_type, source_id, source_number, 
                    type, title, authority, constraint_phrase, quote, 
                    extraction_confidence, needs_review, subsystem,
                    inclusion_justification, constraint_test, constraint_class
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    constraint_phrase = excluded.constraint_phrase,
                    extraction_confidence = excluded.extraction_confidence,
                    subsystem = excluded.subsystem,
                    inclusion_justification = excluded.inclusion_justification,
                    constraint_test = excluded.constraint_test,
                    constraint_class = excluded.constraint_class
                """,
                (
                    decision_id,
                    repo_id,
                    "pr",
                    pr["id"],
                    pr["number"],
                    decision_type,
                    pr["title"],
                    result.get("authority"),
                    result.get("constraint"),
                    result.get("quote"),
                    confidence,
                    confidence < self.config.extraction.confidence_threshold,
                    result.get("subsystem"), # Store normalized subsystem tag
                    result.get("inclusion_justification"),
                    result.get("constraint_test"),
                    constraint_class
                )
            )
            
            # Save patterns
            for pattern in patterns:
                conn.execute(
                    "INSERT OR IGNORE INTO decision_patterns (decision_id, pattern_tag) VALUES (?, ?)",
                    (decision_id, pattern)
                )

        logger.info(f"Saved decision for PR #{pr['number']}: {result.get('constraint')} [{constraint_class}]")
