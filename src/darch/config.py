import os
import yaml
from pathlib import Path
from typing import Optional, List
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

class GithubConfig(BaseModel):
    rate_limit_buffer: int = 100
    retry_attempts: int = 3
    retry_backoff_base: int = 2
    per_page: int = 100
    timeout: int = 30

class ExtractionConfig(BaseModel):
    model: str = "gpt-4o-mini-2024-07-18"
    max_tokens: int = 2000
    temperature: float = 0.2
    confidence_threshold: float = 0.6
    batch_size: int = 5
    retry_attempts: int = 3
    timeout: int = 60

class AnalysisConfig(BaseModel):
    discussion_tail_percent: int = 30
    authority_proximity_hours: int = 24
    min_comments_for_discussion: int = 3

class DatabaseConfig(BaseModel):
    path: str = "./data/darch.db"

class OutputConfig(BaseModel):
    directory: str = "./output"
    overwrite: bool = False
    include_json: bool = True

class LoggingConfig(BaseModel):
    level: str = "INFO"
    file: Optional[str] = "./logs/darch.log"

class NormalizationConfig(BaseModel):
    constraint_classes: List[str] = Field(default_factory=list)

class Config(BaseModel):
    github: GithubConfig = Field(default_factory=GithubConfig)
    extraction: ExtractionConfig = Field(default_factory=ExtractionConfig)
    analysis: AnalysisConfig = Field(default_factory=AnalysisConfig)
    database: DatabaseConfig = Field(default_factory=DatabaseConfig)
    output: OutputConfig = Field(default_factory=OutputConfig)
    logging: LoggingConfig = Field(default_factory=LoggingConfig)
    repositories: List[str] = Field(default_factory=list)
    normalization: NormalizationConfig = Field(default_factory=NormalizationConfig)

def load_config(config_path: Optional[str] = None) -> Config:
    """Load configuration from YAML file and environment variables."""
    # 1. Determine config file path
    if config_path is None:
        config_path = os.environ.get("DARCH_CONFIG", "config.yaml")

    project_root = Path(__file__).parent.parent.parent.parent # Adjust based on src/darch/config.py location
    
    # Allow passing absolute path or relative to CWD
    path = Path(config_path)
    if not path.is_absolute():
        # Try finding it in CWD first, then project root
        if not path.exists():
            # Fallback to project root if running from elsewhere (for dev mostly)
            # This is a bit hacky, but robust for now
             # Actually, simpler to just rely on execution context or env var
             # Stick to CWD for now as per standard CLI tools
             pass
    
    config_data = {}
    if path.exists():
        with open(path, "r") as f:
            config_data = yaml.safe_load(f) or {}

    # 2. Override with environment variables (if specific logic needed beyond what Pydantic does)
    # Pydantic's BaseSettings handles env vars well, but we are using nested models with YAML source.
    # We can manually override specific critical paths if env vars are set.
    
    if os.environ.get("DARCH_DB_PATH"):
        if "database" not in config_data:
            config_data["database"] = {}
        config_data["database"]["path"] = os.environ.get("DARCH_DB_PATH")

    # 3. Validate and return
    return Config(**config_data)

def get_params():
    # Helper to get params if needed outside of full config load
    pass
