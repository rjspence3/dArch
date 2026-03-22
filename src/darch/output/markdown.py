import logging
from pathlib import Path
from darch.storage.db import Database
from darch.output.timeline import assemble_timeline

logger = logging.getLogger(__name__)

def generate_timeline(repo_id: str, output_path: Path):
    """Generate a Markdown timeline for the given repository."""
    logger.info(f"Generating timeline for {repo_id} to {output_path}")
    
    db = Database()
    with db.get_connection() as conn:
        cursor = conn.execute(
            """
            SELECT d.id, d.source_number, d.title, d.type, d.authority, 
                   d.constraint_phrase, d.quote, d.extracted_at, d.subsystem,
                   d.inclusion_justification, d.constraint_test, d.constraint_class,
                   p.closed_at as date
            FROM decisions d
            JOIN pull_requests p ON d.source_id = p.id
            WHERE d.repo_id = ?
            ORDER BY p.closed_at ASC
            """,
            (repo_id,)
        )
        rows = cursor.fetchall()
        
    content = f"# Structural Constraints: {repo_id}\n\n"
    
    if not rows:
        content += "No validated structural constraints found.\n"
    
    for row in rows:
        # Normalize Data
        d_type = row['type'].title() if row['type'] else "Decision"
        date_str = row['date'][:10] if row['date'] else "Unknown"
        subsystem = row['subsystem'] or "General"
        constraint = row['constraint_phrase'] or "N/A"
        counterfactual = row['constraint_test'] or "N/A"
        quote = row['quote'] or ""
        link = f"https://github.com/{repo_id}/pull/{row['source_number']}"
        constraint_class = row['constraint_class'] or "Unclassified"

        # Output Format
        content += f"### [{constraint_class}] {constraint}\n\n"
        content += f"**Type:** {d_type}\n"
        content += f"**Date:** {date_str}\n"
        content += f"**Subsystem:** {subsystem}\n"
        content += f"**Counterfactual:** {counterfactual}\n"
        content += f"**Evidence:** \"{quote}\"\n"
        content += f"**Link:** {link}\n\n"
        content += "---\n\n"

    with open(output_path, "w") as f:
        f.write(content)
