import pytest
from darch.storage.db import Database

def test_db_init(tmp_path):
    """Test database initialization."""
    db_path = tmp_path / "test.db"
    db = Database(str(db_path))
    db.init_db()
    
    assert db_path.exists()
    
    with db.get_connection() as conn:
        # Check if tables exist
        cursor = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='decisions'")
        assert cursor.fetchone() is not None

def test_pr_insertion(tmp_path):
    """Test inserting a PR."""
    db_path = tmp_path / "test.db"
    db = Database(str(db_path))
    db.init_db()
    
    with db.get_connection() as conn:
        # Insert repo first (FK constraint)
        conn.execute("INSERT INTO repositories (id, owner, name) VALUES (?, ?, ?)", ("owner/repo", "owner", "repo"))
        
        conn.execute(
            """
            INSERT INTO pull_requests (repo_id, number, title, state, raw_json) 
            VALUES (?, ?, ?, ?, ?)
            """,
            ("owner/repo", 1, "Test PR", "closed", "{}")
        )
        
        cursor = conn.execute("SELECT title FROM pull_requests WHERE number = 1")
        assert cursor.fetchone()[0] == "Test PR"
