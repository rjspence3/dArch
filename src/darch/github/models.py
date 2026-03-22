from datetime import datetime
from typing import Optional, List, Any, Dict
from pydantic import BaseModel, Field

class GitHubUser(BaseModel):
    login: str
    id: int
    type: str

class GitHubLabel(BaseModel):
    id: int
    name: str
    color: str
    description: Optional[str] = None

class GitHubIssue(BaseModel):
    id: int
    number: int
    title: str
    body: Optional[str] = None
    state: str
    created_at: datetime
    updated_at: datetime
    closed_at: Optional[datetime] = None
    user: GitHubUser
    labels: List[GitHubLabel] = []
    # HTML URL for convenience
    html_url: str

class GitHubPR(BaseModel):
    id: int
    number: int
    title: str
    body: Optional[str] = None
    state: str
    created_at: datetime
    updated_at: datetime
    closed_at: Optional[datetime] = None
    merged_at: Optional[datetime] = None
    user: GitHubUser
    merged_by: Optional[GitHubUser] = None
    # For extraction
    head: Dict[str, Any]
    base: Dict[str, Any]
    labels: List[GitHubLabel] = []
    html_url: str

class GitHubComment(BaseModel):
    id: int
    body: Optional[str] # Can be None in some rare cases or deletions
    user: GitHubUser
    created_at: datetime
    updated_at: datetime
    html_url: str
