import json
import logging
from pathlib import Path
from darch.storage.db import Database

logger = logging.getLogger(__name__)

def export_json(repo_id: str, output_path: Path):
    """Export decisions to JSON."""
    logger.info(f"Exporting JSON for {repo_id} to {output_path}")
    
    db = Database()
    with db.get_connection() as conn:
        cursor = conn.execute(
            """
            SELECT d.*, 
                   (SELECT GROUP_CONCAT(pattern_tag, ', ') FROM decision_patterns WHERE decision_id = d.id) as patterns
            FROM decisions d
            WHERE d.repo_id = ?
            """,
            (repo_id,)
        )
        # Convert rows to dicts
        decisions = [dict(row) for row in cursor.fetchall()]

    with open(output_path, "w") as f:
        json.dump(decisions, f, indent=2, default=str)
