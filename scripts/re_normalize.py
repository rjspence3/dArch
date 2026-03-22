#!/usr/bin/env python3
import sys
import logging
from pathlib import Path

# Add src to path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root / "src"))

from darch.storage.db import Database
from darch.analysis.normalization import ConstraintNormalizer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("re_normalize")

def main():
    db = Database()
    normalizer = ConstraintNormalizer()
    
    with db.get_connection() as conn:
        # Fetch all decisions
        cursor = conn.execute(
            """
            SELECT id, constraint_phrase, constraint_test, inclusion_justification, quote, subsystem, constraint_class
            FROM decisions
            """
        )
        decisions = cursor.fetchall()
        
        logger.info(f"Found {len(decisions)} decisions to re-normalize.")
        
        updated_count = 0
        changed_count = 0
        
        for row in decisions:
            id = row[0]
            constraint = row[1] or ""
            test = row[2] or ""
            justification = row[3] or ""
            quote = row[4] or ""
            subsystem = row[5] or ""
            old_class = row[6]
            
            context = f"{constraint} {test} {justification} {quote}"
            new_class = normalizer.normalize(context, subsystem=subsystem)
            
            if new_class != old_class:
                logger.info(f"[{id}] Changed: '{old_class}' -> '{new_class}'")
                conn.execute(
                    "UPDATE decisions SET constraint_class = ? WHERE id = ?",
                    (new_class, id)
                )
                changed_count += 1
            
            updated_count += 1
            
        logger.info(f"Processed {updated_count} decisions. Updated {changed_count} classifications.")

if __name__ == "__main__":
    main()
