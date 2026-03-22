import logging
import json
from pathlib import Path
from typing import List, Dict, Tuple, Optional
from darch.storage.db import Database

logger = logging.getLogger(__name__)

class PatternAnalyzer:
    def __init__(self, db: Database):
        self.db = db

    def compare_repos(self, repos: List[str], output_path: Optional[Path] = None):
        """Compare constraint patterns across repositories."""
        
        # 1. Get constraint class counts per repo
        classes_by_repo = {}
        total_decisions_by_repo = {}
        
        with self.db.get_connection() as conn:
            for repo in repos:
                # Count total validated decisions
                count_cursor = conn.execute(
                    "SELECT COUNT(*) FROM decisions WHERE repo_id = ?", (repo,)
                )
                total_decisions_by_repo[repo] = count_cursor.fetchone()[0]

                # Count by class
                cursor = conn.execute(
                    """
                    SELECT constraint_class, COUNT(*) as count 
                    FROM decisions
                    WHERE repo_id = ?
                    AND constraint_class IS NOT NULL
                    GROUP BY constraint_class
                    ORDER BY count DESC
                    """,
                    (repo,)
                )
                classes_by_repo[repo] = {row[0]: row[1] for row in cursor.fetchall()}

        # Output Markdown
        content = f"# Comparative Analysis: {', '.join(repos)}\n\n"
        
        content += "## Structural Constraint Frequency\n"
        content += "Constraint classes vs. % of projects containing at least one decision of this type.\n\n"
        
        # Calculate % of projects containing each class
        all_classes = set()
        for c_map in classes_by_repo.values():
            all_classes.update(c_map.keys())
            
        class_persistence = {}
        for cls in all_classes:
            projects_with_class = sum(1 for r in repos if classes_by_repo[r].get(cls, 0) > 0)
            class_persistence[cls] = (projects_with_class / len(repos)) * 100
            
        # Table 1: Cross-Project Recurrence
        content += "| Constraint Class | % Projects | " + " | ".join(repos) + " |\n"
        content += "|-|-" + "-|-".join(["-"*len(r) for r in repos]) + "-|\n"
        
        sorted_classes = sorted(all_classes, key=lambda c: class_persistence[c], reverse=True)
        
        for cls in sorted_classes:
            pct = f"{class_persistence[cls]:.0f}%"
            counts = [str(classes_by_repo[r].get(cls, 0)) for r in repos]
            row = f"| {cls} | {pct} | " + " | ".join(counts) + " |\n"
            content += row

        content += "\n## Insights\n\n"
        content += "- **Universal Invariants:** Classes with >80% recurrence represent fundamental constraints of the genre/domain.\n"
        content += "- **Specialized Constraints:** Classes with low recurrence may indicate unique architectural bets or sub-genre requirements.\n"

        if output_path:
            with open(output_path, "w") as f:
                f.write(content)
            return str(output_path)
        else:
            return content

    def get_status(self, repo: Optional[str] = None) -> str:
        with self.db.get_connection() as conn:
            if repo:
                cursor = conn.execute(
                    "SELECT pr_count, issue_count FROM repositories WHERE id = ?", (repo,)
                )
                res = cursor.fetchone()
                if not res:
                    return f"Repository {repo} not found in DB."
                
                dec_cursor = conn.execute(
                    "SELECT COUNT(*) FROM decisions WHERE repo_id = ?", (repo,)
                )
                dec_count = dec_cursor.fetchone()[0]
                
                return f"""Repository: {repo}
PRs Fetched: {res[0]}
Decisions Extracted: {dec_count}
"""
            else:
                 # TODO: Global status
                 return "Global status not implemented"
