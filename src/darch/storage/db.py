import sqlite3
import logging
from pathlib import Path
from typing import Optional, Any
from contextlib import contextmanager
from darch.config import load_config

logger = logging.getLogger(__name__)

class Database:
    def __init__(self, db_path: Optional[str] = None):
        config = load_config()
        self.db_path = Path(db_path or config.database.path)

    def init_db(self, force: bool = False):
        """Initialize the database schema."""
        if not self.db_path.parent.exists():
            logger.info(f"Creating directory {self.db_path.parent}")
            self.db_path.parent.mkdir(parents=True, exist_ok=True)

        if self.db_path.exists() and force:
            logger.warning(f"Deleting existing database at {self.db_path}")
            self.db_path.unlink()
        
        # Only initialize if it doesn't exist or we just deleted it
        if not self.db_path.exists():
            logger.info(f"Initializing database at {self.db_path}")
            self._apply_schema()
        else:
             # Basic check to see if tables exist, or run migrations (out of scope for MVP?)
             # Re-running schema IF NOT EXISTS handles this decently well for MVP
             self._apply_schema()
             logger.info(f"Database already exists at {self.db_path}")

    def _apply_schema(self):
        schema_path = Path(__file__).parent / "schema.sql"
        if not schema_path.exists():
            raise FileNotFoundError(f"Schema file not found at {schema_path}")

        with schema_path.open("r") as f:
            schema_sql = f.read()

        with self.get_connection() as conn:
            conn.executescript(schema_sql)

    @contextmanager
    def get_connection(self):
        """Get a database connection."""
        conn = sqlite3.connect(str(self.db_path))
        # Enable foreign keys
        conn.execute("PRAGMA foreign_keys = ON")
        # Return rows as sqlite3.Row objects (dict-like)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

def init_database(path: Optional[Path] = None, force: bool = False):
    """Helper function to initialize DB from CLI."""
    db = Database(str(path) if path else None)
    db.init_db(force=force)
