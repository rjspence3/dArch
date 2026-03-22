# Decision Archaeology — plan.md

## 1. Purpose

Build a **comparative decision archaeology system** that reconstructs how complex software projects evolve through **decisions and anti-decisions**, using **only public historical data**.

The product surfaces:

* Structural decision patterns studios avoid examining
* Cross-project comparisons that cannot be built internally
* Reusable decision archetypes and constraint cascades
* Safe, external retrospection via third-party history

**Explicitly out of scope:**

* Evaluation of current teams
* Behavioral monitoring
* Optimization or recommendation engines
* State-change or productivity tracking

---

## 2. Core Thesis

> Projects are shaped more by **constraints established through anti-decisions** than by features that ship.

By reconstructing **decision and anti-decision timelines**, we can explain:

* Why systems look the way they do
* Why certain ideas repeatedly fail
* How early constraints propagate into long-term structure

This understanding is valuable **without intervention**.

---

## 3. Scope Constraints (Non-Negotiable)

1. **Public data only**

   * GitHub issues, PRs, commits
   * Public mailing lists / forums if needed

2. **Historical only**

   * No live monitoring
   * No integrations into active workflows

3. **Comparative by design**

   * Always framed against other projects
   * Patterns > judgments

4. **Pattern-oriented, not evaluative**

   * No scoring of people or teams
   * No recommendations or prescriptions

---

## 4. Target Data Sources (v1)

### Primary

* Open-source game / engine repositories with:

  * Long history
  * Active PR review culture
  * Clear maintainer authority

Examples (initial candidates):

* Open-source RTS / engine projects
* Long-running game remakes

### Signals of Interest

* Issues closed as: `won't fix`, `not planned`, `by design`
* PRs closed without merge
* Reverted PRs
* PRs merged after architectural debate

---

## 5. What Counts as a Decision (Strict Definition)

A decision must have:

* A **clear outcome** (accepted / rejected / reverted)
* A **timestamp**
* An **authority voice** (closer / merger)
* Some **stated or implied rationale**
* Downstream **system impact or constraint**

Anything without closure is noise.

---

## 6. Decision & Anti-Decision Timeline Model

Each timeline captures causal structure:

1. Proposal appears
2. Debate and alternatives explored
3. **Decision or anti-decision occurs**
4. Constraint is established
5. Later decisions reference or work around that constraint
6. Observable system shape emerges

The goal is to reconstruct **before → after**, not summarize discussion.

---

## 7. Extraction Approach (MVP-Level)

### Step 1: Event Identification

* Enumerate:

  * Issue close events
  * PR merge events
  * PR close-without-merge events
  * Revert commits

### Step 2: Context Window Expansion

* For each event, collect:

  * Comments
  * Review threads
  * Linked issues
* Focus on final 20–30% of discussion where closure occurs

### Step 3: Authority Detection

* Identify decision-maker by:

  * Merge / close permissions
  * Proximity to closure timestamp

### Step 4: Rationale Fragment Extraction

* Extract constraint language:

  * Maintenance burden
  * Scope control
  * Performance risk
  * Cross-platform impact
  * Philosophical alignment

No full summarization required; quotes + tokens are sufficient.

---

## 8. Constraint & Pattern Modeling

### Constraint Tokens

Examples:

* "maintenance cost"
* "sets a precedent"
* "out of scope"
* "architectural lock-in"

### Pattern Archetypes (Initial)

* Maintenance veto spiral
* Deferred-forever anti-decision
* Philosophy lock-in
* Reversion-driven learning loop
* Constraint cascade

Patterns are **named**, not judged.

---

## 9. Comparative Layer (Key Differentiator)

For each pattern:

* Show occurrences across multiple projects
* Highlight similarities in rationale language
* Contrast downstream outcomes

The value is the **comparison**, not the extraction.

---

## 10. MVP Artifact (Not a Platform)

The MVP produces **one primary artifact**:

> A decision / anti-decision timeline for a single subsystem, annotated with cross-project pattern references.

Format:

* Narrative + linked evidence
* Quotes, timestamps, and causal links
* No dashboards, no live UI

---

## 11. Falsifiability Criteria

The MVP succeeds if:

* A knowledgeable reader agrees the reconstructed rationale is accurate
* At least one non-obvious constraint is surfaced
* The timeline explains current system structure convincingly

The MVP fails if:

* Output is generic or fluffy
* Rationale cannot be tied to evidence
* No clear causal story emerges

---

## 12. Explicit Non-Goals

This project will NOT:

* Tell teams what to do
* Judge decision quality
* Optimize processes
* Track behavior over time
* Replace documentation

---

## 13. Future (Explicitly Out of Scope for v1)

* Live decision tracking
* State-change measurement
* Internal studio integrations
* Prescriptive analytics

These may exist as **separate products**, not extensions.

---

## 14. Guiding Principle

> We do not study people or performance.
> We study **how constraints emerge and shape systems over time**.

---

## 15. Target Repositories (MVP)

### Primary Targets
Projects selected for: long history, visible decision culture, architectural debates.

| Repository | Domain | History | Why Selected |
|------------|--------|---------|--------------|
| `godotengine/godot` | Game Engine | 10+ years | Rich "won't fix" culture, clear maintainer voice |
| `openrct2/OpenRCT2` | Game Remake | 8+ years | Reverse-engineering decisions, scope debates |
| `bevyengine/bevy` | Game Engine | 4+ years | ECS architecture debates, rapid evolution |
| `o3de/o3de` | Game Engine | 3+ years (public) | Amazon → Open Source transition artifacts |
| `libgdx/libgdx` | Game Framework | 12+ years | Long-running, cross-platform constraint decisions |

### Backup Targets (Non-Gaming)
| Repository | Domain | Why Selected |
|------------|--------|--------------|
| `neovim/neovim` | Editor | Fork decisions, Vim compatibility constraints |
| `zed-industries/zed` | Editor | Recent, active architectural debates |
| `servo/servo` | Browser Engine | Mozilla → Independent transition |

### Selection Criteria
- Minimum 1,000 closed PRs
- Minimum 500 closed issues with labels
- English-language discussions
- Public decision-making (not Slack/Discord-hidden)

---

## 16. LLM Usage (Extraction, Not Synthesis)

### Where LLM IS Used
| Task | Model | Purpose |
|------|-------|---------|
| Rationale extraction | GPT-4o-mini | Extract constraint phrases from PR comments |
| Pattern classification | GPT-4o-mini | Tag decisions with archetype labels |
| Quote selection | GPT-4o-mini | Identify most relevant 2-3 quotes per decision |

### Where LLM is NOT Used
| Task | Why Not |
|------|---------|
| Timeline generation | Must be deterministic from event data |
| Cross-project comparison | Rule-based pattern matching |
| Final narrative | Human-authored for accuracy |

### Extraction Prompt Template
```
You are extracting decision rationale from a GitHub PR discussion.

Context: This PR was {merged|closed without merge|reverted}.

Extract:
1. The PRIMARY constraint cited (one phrase, e.g., "maintenance burden")
2. The AUTHORITY voice (who made the decision)
3. The KEY QUOTE (1-2 sentences that best capture the rationale)

Discussion:
{pr_comments}

Output JSON:
{
  "constraint": "...",
  "authority": "username",
  "quote": "...",
  "confidence": 0.0-1.0
}
```

---

## 17. Output Format (Decision Timeline)

### Document Structure
```markdown
# Decision Archaeology: [Subsystem Name]
## Repository: [owner/repo]
## Analysis Period: [date range]

---

## Executive Summary
[2-3 sentences: What constraint shaped this subsystem?]

---

## Timeline

### Decision 1: [Title]
**Date:** YYYY-MM-DD
**Type:** Anti-Decision (Rejected)
**PR/Issue:** #1234

**Context:**
[1-2 sentences: What was proposed?]

**Rationale:**
> "[Direct quote from authority]"
— @username (maintainer)

**Constraint Established:**
[One phrase: What became impossible after this?]

**Evidence Links:**
- PR: https://github.com/...
- Discussion: https://github.com/...

---

### Decision 2: [Title]
...

---

## Pattern Analysis

### Detected Patterns
| Pattern | Occurrences | Example |
|---------|-------------|---------|
| Maintenance Veto | 3 | Decision 1, 4, 7 |
| Scope Lock | 2 | Decision 2, 5 |

### Cross-Project References
- **Similar in Godot:** [link] — Same "maintenance burden" language
- **Contrast in Bevy:** [link] — Opposite decision, different constraint

---

## Appendix: Raw Data
[Link to JSON export of all extracted decisions]
```

### JSON Schema (Raw Export)
```json
{
  "repository": "owner/repo",
  "subsystem": "rendering/shaders",
  "analysis_period": {
    "start": "2020-01-01",
    "end": "2024-01-01"
  },
  "decisions": [
    {
      "id": "d001",
      "title": "Reject custom shader language",
      "type": "anti-decision",
      "date": "2021-03-15",
      "pr_number": 1234,
      "authority": "lead-maintainer",
      "constraint": "maintenance burden",
      "quote": "We cannot maintain a custom language alongside GLSL.",
      "pattern_tags": ["maintenance_veto"],
      "downstream_refs": ["d003", "d007"],
      "extraction_confidence": 0.85
    }
  ],
  "patterns": {
    "maintenance_veto": {
      "count": 3,
      "decisions": ["d001", "d004", "d007"]
    }
  }
}
```

---

## 18. Technical Implementation

### Stack
| Component | Technology |
|-----------|------------|
| Data Collection | GitHub REST API + GraphQL |
| Storage | SQLite (MVP) |
| Extraction | Python + OpenAI API |
| Output | Markdown + JSON |

### GitHub API Queries
```python
# Closed PRs with discussion
GET /repos/{owner}/{repo}/pulls?state=closed&per_page=100

# PR comments
GET /repos/{owner}/{repo}/pulls/{pr_number}/comments

# Issues with specific labels
GET /repos/{owner}/{repo}/issues?labels=wontfix,by-design&state=closed

# Commit for reverts
GET /repos/{owner}/{repo}/commits?message=revert
```

### Rate Limiting
- GitHub API: 5,000 requests/hour (authenticated)
- OpenAI: Batch extraction, ~$0.01 per PR analyzed
- Estimated MVP cost: ~$5-10 for full analysis of one repository

---

## 19. Implementation Checklist

### Phase 1: Data Collection
- [ ] GitHub API client with auth
- [ ] PR fetcher (closed, with comments)
- [ ] Issue fetcher (wontfix, by-design labels)
- [ ] Revert commit detector
- [ ] SQLite schema for raw data

### Phase 2: Extraction
- [ ] LLM extraction pipeline
- [ ] Constraint phrase classifier
- [ ] Authority detection heuristics
- [ ] Pattern tagging

### Phase 3: Output
- [ ] Timeline markdown generator
- [ ] JSON export
- [ ] Cross-project pattern matcher (manual for MVP)

### Phase 4: Validation
- [ ] Review with domain expert
- [ ] Verify quote accuracy
- [ ] Test falsifiability criteria

---

## 20. Project Structure

```
darch/
├── pyproject.toml              # Project metadata, dependencies
├── .env.example                # Required environment variables template
├── config.yaml                 # Default configuration
├── README.md
├── src/
│   └── darch/
│       ├── __init__.py
│       ├── __main__.py         # Entry point for `python -m darch`
│       ├── cli.py              # Typer-based CLI
│       ├── config.py           # Configuration loading (YAML + env)
│       ├── github/
│       │   ├── __init__.py
│       │   ├── client.py       # GitHub API wrapper (REST + GraphQL)
│       │   ├── fetchers.py     # PR, Issue, Commit fetchers
│       │   ├── models.py       # Pydantic models for GitHub entities
│       │   └── rate_limiter.py # Rate limit handling
│       ├── extraction/
│       │   ├── __init__.py
│       │   ├── llm.py          # OpenAI extraction pipeline
│       │   ├── prompts.py      # Prompt templates
│       │   ├── patterns.py     # Pattern classification rules
│       │   └── authority.py    # Authority detection heuristics
│       ├── storage/
│       │   ├── __init__.py
│       │   ├── schema.sql      # SQLite schema
│       │   ├── db.py           # Database operations
│       │   └── migrations/     # Schema migrations
│       ├── output/
│       │   ├── __init__.py
│       │   ├── markdown.py     # Timeline markdown generator
│       │   └── json_export.py  # JSON export
│       └── analysis/
│           ├── __init__.py
│           ├── timeline.py     # Decision timeline builder
│           └── patterns.py     # Cross-project pattern matching
├── tests/
│   ├── conftest.py
│   ├── test_github/
│   ├── test_extraction/
│   ├── test_storage/
│   └── fixtures/               # Sample PR data for testing
├── data/                       # SQLite database location (gitignored)
│   └── .gitkeep
└── output/                     # Generated timelines (gitignored)
    └── .gitkeep
```

---

## 21. Database Schema

```sql
-- schema.sql

-- Repositories being analyzed
CREATE TABLE repositories (
    id TEXT PRIMARY KEY,        -- "owner/repo"
    owner TEXT NOT NULL,
    name TEXT NOT NULL,
    default_branch TEXT,
    fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    pr_count INTEGER,
    issue_count INTEGER
);

-- Pull requests (closed, merged, or reverted)
CREATE TABLE pull_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    repo_id TEXT NOT NULL REFERENCES repositories(id),
    number INTEGER NOT NULL,
    title TEXT,
    body TEXT,
    state TEXT CHECK(state IN ('merged', 'closed', 'open')),
    was_reverted BOOLEAN DEFAULT FALSE,
    revert_pr_number INTEGER,
    closed_at TIMESTAMP,
    merged_at TIMESTAMP,
    merged_by TEXT,
    closed_by TEXT,
    author TEXT,
    labels TEXT,                -- JSON array
    raw_json TEXT,              -- Full API response for debugging
    fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(repo_id, number)
);

-- PR comments (both review and issue-style)
CREATE TABLE pr_comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pr_id INTEGER NOT NULL REFERENCES pull_requests(id),
    comment_id INTEGER,         -- GitHub comment ID
    author TEXT NOT NULL,
    body TEXT,
    created_at TIMESTAMP,
    is_review_comment BOOLEAN DEFAULT FALSE,
    in_reply_to INTEGER,        -- Parent comment ID
    UNIQUE(pr_id, comment_id)
);

-- Issues (wontfix, by-design, etc.)
CREATE TABLE issues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    repo_id TEXT NOT NULL REFERENCES repositories(id),
    number INTEGER NOT NULL,
    title TEXT,
    body TEXT,
    state TEXT,
    closed_at TIMESTAMP,
    closed_by TEXT,
    author TEXT,
    labels TEXT,                -- JSON array
    fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(repo_id, number)
);

-- Issue comments
CREATE TABLE issue_comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    issue_id INTEGER NOT NULL REFERENCES issues(id),
    comment_id INTEGER,
    author TEXT NOT NULL,
    body TEXT,
    created_at TIMESTAMP,
    UNIQUE(issue_id, comment_id)
);

-- Extracted decisions
CREATE TABLE decisions (
    id TEXT PRIMARY KEY,        -- Format: "repo_id:pr_or_issue:number:idx"
    repo_id TEXT NOT NULL REFERENCES repositories(id),
    source_type TEXT CHECK(source_type IN ('pr', 'issue')),
    source_id INTEGER,          -- References pull_requests.id or issues.id
    source_number INTEGER,      -- PR or issue number for display
    type TEXT CHECK(type IN ('decision', 'anti-decision')),
    title TEXT NOT NULL,
    authority TEXT,             -- Username of decision-maker
    constraint_phrase TEXT,     -- Primary constraint (e.g., "maintenance burden")
    quote TEXT,                 -- Key quote from discussion
    extraction_confidence REAL CHECK(extraction_confidence >= 0 AND extraction_confidence <= 1),
    needs_review BOOLEAN DEFAULT FALSE,
    subsystem TEXT,             -- Optional: area of codebase affected
    date TIMESTAMP,
    extracted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Decision pattern tags (many-to-many)
CREATE TABLE decision_patterns (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    decision_id TEXT NOT NULL REFERENCES decisions(id),
    pattern_tag TEXT NOT NULL,  -- e.g., "maintenance_veto", "scope_lock"
    UNIQUE(decision_id, pattern_tag)
);

-- Links between decisions (references, supersedes, contradicts)
CREATE TABLE decision_links (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_decision TEXT NOT NULL REFERENCES decisions(id),
    to_decision TEXT NOT NULL REFERENCES decisions(id),
    link_type TEXT CHECK(link_type IN ('references', 'supersedes', 'contradicts', 'enables')),
    confidence REAL,
    UNIQUE(from_decision, to_decision, link_type)
);

-- Cross-project pattern instances (for comparison)
CREATE TABLE pattern_instances (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pattern_tag TEXT NOT NULL,
    repo_id TEXT NOT NULL REFERENCES repositories(id),
    decision_id TEXT NOT NULL REFERENCES decisions(id),
    similarity_score REAL,      -- How closely matches the archetype
    notes TEXT
);

-- Indexes for common queries
CREATE INDEX idx_pr_repo_state ON pull_requests(repo_id, state);
CREATE INDEX idx_pr_closed_at ON pull_requests(closed_at);
CREATE INDEX idx_decisions_repo ON decisions(repo_id);
CREATE INDEX idx_decisions_type ON decisions(type);
CREATE INDEX idx_decisions_pattern ON decision_patterns(pattern_tag);
CREATE INDEX idx_pattern_instances ON pattern_instances(pattern_tag, repo_id);
```

---

## 22. Configuration

### Environment Variables (.env.example)

```bash
# Required: GitHub Personal Access Token
# Scopes needed: public_repo (for public repos only)
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Required: OpenAI API Key
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Optional: Override config file location
DARCH_CONFIG=/path/to/config.yaml

# Optional: Override database location
DARCH_DB_PATH=/path/to/darch.db
```

### Configuration File (config.yaml)

```yaml
# config.yaml - Default configuration for Decision Archaeology

github:
  # Stop fetching when this many rate limit requests remain
  rate_limit_buffer: 100
  # Number of retry attempts for failed requests
  retry_attempts: 3
  # Base for exponential backoff (seconds)
  retry_backoff_base: 2
  # Maximum items per API page
  per_page: 100
  # Request timeout (seconds)
  timeout: 30

extraction:
  # OpenAI model for extraction tasks
  model: "gpt-4o-mini-2024-07-18"
  # Maximum tokens per extraction request
  max_tokens: 2000
  # Temperature for extraction (lower = more deterministic)
  temperature: 0.2
  # Discard extractions below this confidence
  confidence_threshold: 0.6
  # PRs to batch per extraction request
  batch_size: 5
  # Retry attempts for OpenAI API
  retry_attempts: 3
  # Timeout per request (seconds)
  timeout: 60

analysis:
  # Focus on final N% of discussion for decision extraction
  discussion_tail_percent: 30
  # Time window (hours) for "proximity to closure"
  authority_proximity_hours: 24
  # Minimum comments to consider a PR "discussed"
  min_comments_for_discussion: 3

database:
  # SQLite database path (relative to project root or absolute)
  path: "./data/darch.db"

output:
  # Directory for generated timelines
  directory: "./output"
  # Overwrite existing files
  overwrite: false
  # Include raw JSON alongside markdown
  include_json: true

logging:
  # Logging level: DEBUG, INFO, WARNING, ERROR
  level: INFO
  # Log file path (null for stdout only)
  file: "./logs/darch.log"
```

---

## 23. CLI Interface

### Entry Point

```python
# src/darch/__main__.py
from darch.cli import app

if __name__ == "__main__":
    app()
```

### CLI Commands (Typer)

```python
# src/darch/cli.py
import typer
from pathlib import Path
from typing import Optional
from darch.config import load_config
from darch.github.fetchers import fetch_repository
from darch.extraction.llm import extract_decisions
from darch.output.markdown import generate_timeline
from darch.storage.db import init_database

app = typer.Typer(
    name="darch",
    help="Decision Archaeology: Reconstruct decision timelines from public repositories"
)

@app.command()
def init(
    db_path: Optional[Path] = typer.Option(None, "--db", help="Database path"),
    force: bool = typer.Option(False, "--force", help="Overwrite existing database")
):
    """Initialize the database schema."""
    config = load_config()
    path = db_path or Path(config.database.path)
    init_database(path, force=force)
    typer.echo(f"Database initialized at {path}")

@app.command()
def fetch(
    repo: str = typer.Argument(..., help="Repository in 'owner/repo' format"),
    since: Optional[str] = typer.Option(None, "--since", help="Start date (YYYY-MM-DD)"),
    until: Optional[str] = typer.Option(None, "--until", help="End date (YYYY-MM-DD)"),
    include_issues: bool = typer.Option(True, "--issues/--no-issues", help="Fetch issues"),
    labels: Optional[str] = typer.Option("wontfix,by-design,not-planned", "--labels", help="Issue labels to fetch")
):
    """Fetch PRs and issues from a GitHub repository."""
    config = load_config()
    typer.echo(f"Fetching data from {repo}...")
    stats = fetch_repository(
        repo=repo,
        since=since,
        until=until,
        include_issues=include_issues,
        labels=labels.split(",") if labels else [],
        config=config
    )
    typer.echo(f"Fetched {stats['prs']} PRs, {stats['issues']} issues, {stats['comments']} comments")

@app.command()
def extract(
    repo: str = typer.Argument(..., help="Repository in 'owner/repo' format"),
    subsystem: Optional[str] = typer.Option(None, "--subsystem", help="Filter by subsystem/path"),
    force: bool = typer.Option(False, "--force", help="Re-extract all decisions")
):
    """Extract decisions from fetched data using LLM."""
    config = load_config()
    typer.echo(f"Extracting decisions from {repo}...")
    count = extract_decisions(repo=repo, subsystem=subsystem, force=force, config=config)
    typer.echo(f"Extracted {count} decisions")

@app.command()
def timeline(
    repo: str = typer.Argument(..., help="Repository in 'owner/repo' format"),
    subsystem: Optional[str] = typer.Option(None, "--subsystem", help="Filter by subsystem"),
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="Output file path"),
    format: str = typer.Option("markdown", "--format", "-f", help="Output format: markdown, json")
):
    """Generate decision timeline for a repository."""
    config = load_config()
    output_path = output or Path(config.output.directory) / f"{repo.replace('/', '_')}_timeline.md"
    generate_timeline(repo=repo, subsystem=subsystem, output=output_path, format=format, config=config)
    typer.echo(f"Timeline written to {output_path}")

@app.command()
def compare(
    repos: list[str] = typer.Argument(..., help="Repositories to compare (2+)"),
    pattern: Optional[str] = typer.Option(None, "--pattern", help="Filter by pattern tag"),
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="Output file path")
):
    """Compare patterns across multiple repositories."""
    if len(repos) < 2:
        typer.echo("Error: Need at least 2 repositories to compare", err=True)
        raise typer.Exit(1)
    # ... implementation
    typer.echo(f"Comparison written to {output}")

@app.command()
def status(
    repo: Optional[str] = typer.Option(None, "--repo", help="Filter by repository")
):
    """Show status of fetched data and extractions."""
    # ... implementation showing PR counts, decision counts, etc.

if __name__ == "__main__":
    app()
```

### Example Usage

```bash
# Initialize database
darch init

# Fetch data from a repository
darch fetch godotengine/godot --since 2020-01-01 --labels "wontfix,by-design"

# Extract decisions
darch extract godotengine/godot --subsystem rendering

# Generate timeline
darch timeline godotengine/godot --subsystem rendering -o godot_rendering.md

# Compare patterns across repos
darch compare godotengine/godot bevyengine/bevy --pattern maintenance_veto

# Check status
darch status --repo godotengine/godot
```

---

## 24. Error Handling

### Error Types and Handling Policy

| Error Type | Detection | Handling | User Feedback |
|------------|-----------|----------|---------------|
| **GitHub 401 (Unauthorized)** | HTTP status | Exit with error | "Invalid GitHub token. Check GITHUB_TOKEN." |
| **GitHub 403 (Rate Limit)** | HTTP status + headers | Wait until reset, retry | "Rate limited. Waiting until {reset_time}..." |
| **GitHub 403 (Forbidden)** | HTTP status | Skip repo | "Access denied to {repo}. Skipping." |
| **GitHub 404 (Not Found)** | HTTP status | Log warning, skip item | "PR #{num} not found. Skipping." |
| **GitHub 5xx (Server Error)** | HTTP status | Retry with backoff (3x) | "GitHub API error. Retrying..." |
| **GitHub Timeout** | Connection timeout | Retry with backoff (3x) | "Request timed out. Retrying..." |
| **OpenAI 401 (Invalid Key)** | HTTP status | Exit with error | "Invalid OpenAI API key." |
| **OpenAI 429 (Rate Limit)** | HTTP status | Exponential backoff (5x) | "OpenAI rate limited. Waiting..." |
| **OpenAI 500/503** | HTTP status | Retry with backoff (3x) | "OpenAI service error. Retrying..." |
| **OpenAI Timeout** | Request timeout | Retry once | "OpenAI timeout. Retrying..." |
| **Extraction Confidence < 0.6** | LLM response | Store with `needs_review=True` | (Silent, logged) |
| **Extraction Parse Error** | JSON parse failure | Log error, skip PR | (Silent, logged as warning) |
| **Missing Authority** | Null authority in response | Store with `authority=null` | (Silent, flagged in output) |
| **Database Lock** | SQLite error | Retry after delay | "Database busy. Retrying..." |
| **Disk Full** | Write error | Exit with error | "Disk full. Free space and retry." |

### Retry Logic Implementation

```python
# src/darch/github/rate_limiter.py
import time
import httpx
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)

class RateLimitExceeded(Exception):
    def __init__(self, reset_time: int):
        self.reset_time = reset_time

class GitHubClient:
    def __init__(self, token: str, rate_limit_buffer: int = 100):
        self.client = httpx.Client(
            headers={"Authorization": f"token {token}"},
            timeout=30.0
        )
        self.rate_limit_buffer = rate_limit_buffer

    def check_rate_limit(self, response: httpx.Response):
        remaining = int(response.headers.get("X-RateLimit-Remaining", 1000))
        reset_time = int(response.headers.get("X-RateLimit-Reset", 0))

        if remaining < self.rate_limit_buffer:
            wait_seconds = max(0, reset_time - time.time()) + 1
            raise RateLimitExceeded(reset_time)

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=2, min=1, max=60),
        retry=retry_if_exception_type((httpx.HTTPStatusError, httpx.TimeoutException))
    )
    def get(self, url: str) -> dict:
        response = self.client.get(url)

        if response.status_code == 403:
            self.check_rate_limit(response)

        response.raise_for_status()
        return response.json()
```

---

## 25. Dependencies

### pyproject.toml

```toml
[project]
name = "darch"
version = "0.1.0"
description = "Decision Archaeology: Reconstruct decision timelines from public repositories"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "httpx>=0.27.0",
    "openai>=1.0.0",
    "typer[all]>=0.12.0",
    "pyyaml>=6.0.0",
    "pydantic>=2.0.0",
    "tenacity>=8.2.0",
    "python-dotenv>=1.0.0",
    "rich>=13.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "pytest-cov>=4.1.0",
    "ruff>=0.1.0",
    "mypy>=1.5.0",
]

[project.scripts]
darch = "darch.cli:app"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.mypy]
python_version = "3.11"
strict = true
```

---

## 26. Build Order (Sequenced)

### Phase 1: Foundation (Days 1-2)
**Dependencies: None**

1. `pyproject.toml` — Project metadata and dependencies
2. `src/darch/__init__.py` — Package initialization
3. `src/darch/config.py` — Configuration loading (Pydantic models)
4. `.env.example` — Environment variable template
5. `config.yaml` — Default configuration
6. `src/darch/storage/schema.sql` — SQLite schema
7. `src/darch/storage/db.py` — Database initialization and helpers

**Exit Criteria:** `darch init` creates database

### Phase 2: GitHub Data Collection (Days 3-5)
**Dependencies: Phase 1 complete**

1. `src/darch/github/models.py` — Pydantic models for GitHub entities
2. `src/darch/github/rate_limiter.py` — Rate limit handling
3. `src/darch/github/client.py` — HTTP client with retry logic
4. `src/darch/github/fetchers.py` — PR, Issue, Comment fetchers
5. `src/darch/cli.py` — Add `fetch` command

**Exit Criteria:** `darch fetch godotengine/godot` populates database

### Phase 3: LLM Extraction (Days 6-8)
**Dependencies: Phase 2 complete**

1. `src/darch/extraction/prompts.py` — Prompt templates
2. `src/darch/extraction/llm.py` — OpenAI API wrapper
3. `src/darch/extraction/authority.py` — Authority detection heuristics
4. `src/darch/extraction/patterns.py` — Pattern classification
5. `src/darch/cli.py` — Add `extract` command

**Exit Criteria:** `darch extract` creates decision records

### Phase 4: Output Generation (Days 9-10)
**Dependencies: Phase 3 complete**

1. `src/darch/analysis/timeline.py` — Decision timeline builder
2. `src/darch/output/markdown.py` — Markdown generator
3. `src/darch/output/json_export.py` — JSON export
4. `src/darch/cli.py` — Add `timeline` command

**Exit Criteria:** `darch timeline` produces valid markdown

### Phase 5: Analysis & Comparison (Days 11-12)
**Dependencies: Phase 4 complete**

1. `src/darch/analysis/patterns.py` — Cross-project pattern matching
2. `src/darch/cli.py` — Add `compare` and `status` commands

**Exit Criteria:** `darch compare` produces comparison document

### Phase 6: Testing & Validation (Days 13-14)
**Dependencies: All phases complete**

1. `tests/fixtures/` — Sample PR data
2. `tests/test_github/` — GitHub client tests
3. `tests/test_extraction/` — Extraction pipeline tests
4. `tests/test_storage/` — Database operation tests
5. Integration test: Full pipeline on known repository

**Exit Criteria:** >80% test coverage, MVP artifact for Godot validated

---

## 27. Testing Requirements

### Unit Tests

```python
# tests/test_extraction/test_prompts.py

def test_extraction_prompt_format():
    """Prompt template produces valid format."""
    prompt = build_extraction_prompt(
        state="merged",
        comments=["Great work!", "One concern about performance..."]
    )
    assert "{merged|closed without merge|reverted}" not in prompt
    assert "merged" in prompt

def test_extraction_confidence_threshold():
    """Low confidence extractions are flagged."""
    result = parse_extraction_response({
        "constraint": "maintenance burden",
        "authority": "lead-dev",
        "quote": "...",
        "confidence": 0.4
    })
    assert result.needs_review == True

def test_authority_detection_merge_event():
    """Authority is correctly identified from merge event."""
    authority = detect_authority(
        pr=mock_pr(merged_by="maintainer"),
        comments=[
            Comment(author="contributor", body="Please merge"),
            Comment(author="maintainer", body="LGTM, merging"),
        ]
    )
    assert authority == "maintainer"
```

### Integration Tests

```python
# tests/test_integration.py

def test_full_pipeline_single_pr(mock_github_api, mock_openai_api):
    """Full pipeline processes a single PR end-to-end."""
    # Setup
    mock_github_api.add_pr(number=1234, state="closed", ...)
    mock_openai_api.add_response(confidence=0.8, ...)

    # Execute
    fetch_repository("test/repo")
    extract_decisions("test/repo")
    output = generate_timeline("test/repo")

    # Verify
    assert "Decision 1" in output
    assert "#1234" in output
```

### Fixtures

```json
// tests/fixtures/sample_pr.json
{
  "number": 1234,
  "title": "Add custom shader language support",
  "state": "closed",
  "merged_at": null,
  "closed_at": "2021-03-15T10:30:00Z",
  "closed_by": {"login": "lead-maintainer"},
  "comments": [
    {
      "author": "contributor",
      "body": "This would make shader development much easier",
      "created_at": "2021-03-10T08:00:00Z"
    },
    {
      "author": "lead-maintainer",
      "body": "We cannot maintain a custom language alongside GLSL. Closing as wontfix.",
      "created_at": "2021-03-15T10:29:00Z"
    }
  ]
}
```

### Coverage Targets

| Component | Minimum | Critical Paths |
|-----------|---------|----------------|
| GitHub Client | 70% | 90% |
| Extraction (prompts) | 80% | 95% |
| Storage | 75% | 90% |
| CLI | 60% | 80% |
| Overall | >80% | - |

### CI/CD Integration

```yaml
# .github/workflows/test.yml
name: dArch Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install -e ".[dev]"
      - name: Run tests with coverage
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: pytest tests/ --cov=src/darch --cov-report=xml --cov-fail-under=80
      - uses: codecov/codecov-action@v3
      - name: Type check
        run: mypy src/darch
      - name: Lint
        run: ruff check src/
```

---

## 28. Success Criteria (Quantified)

### MVP Artifact Validation

| Criterion | Metric | Target |
|-----------|--------|--------|
| Decisions extracted | Count per repo | ≥ 50 for Godot |
| Confidence threshold pass | % above 0.6 | ≥ 80% |
| Authority identified | % with non-null authority | ≥ 90% |
| Quote accuracy | Manual verification sample | 95% accurate |
| Pattern classification | % tagged with ≥1 pattern | ≥ 70% |
| Causal links | Average links per decision | ≥ 0.5 |

### Falsifiability Test (from Section 11)

- [ ] Domain expert agrees reconstruction is accurate
- [ ] At least one non-obvious constraint surfaced
- [ ] Timeline explains current system structure

### Performance Targets

| Operation | Target |
|-----------|--------|
| Fetch 1,000 PRs | < 10 minutes |
| Extract 100 decisions | < 5 minutes |
| Generate timeline | < 30 seconds |
| Database query (any) | < 100ms |

### Cost Targets

| Resource | Target |
|----------|--------|
| GitHub API calls per repo | < 5,000 |
| OpenAI tokens per repo | < 500,000 |
| Estimated cost per repo | < $10 |

---

## 29. Security Requirements

### Threat Model

| Threat | Risk | Attack Vector | Mitigation |
|--------|------|---------------|------------|
| Token Exfiltration | High | Logs, error messages, malicious PRs | Pattern redaction, .gitignore, file permissions |
| Malicious Repo Data | Medium | Injection via PR titles/comments | Input sanitization before storage/LLM |
| LLM Prompt Injection | Medium | Crafted PR content manipulating extraction | Structured prompts, output validation |
| Supply Chain Attack | Low | Compromised dependencies | Pin versions, vulnerability scanning |
| Rate Limit Exhaustion | Low | Excessive API calls | Graceful degradation, caching |

### Trust Boundaries

```
┌─────────────────────────────────────────────────────────────┐
│  EXTERNAL (Untrusted)                                       │
│  - GitHub API responses (PR data, comments, usernames)      │
│  - User-provided repository identifiers                     │
└─────────────────────────┬───────────────────────────────────┘
                          │ Validation & Sanitization
┌─────────────────────────▼───────────────────────────────────┐
│  PROCESSING LAYER (Semi-trusted)                            │
│  - Input validation, data normalization                     │
│  - GitHub data sanitization before storage                  │
└─────────────────────────┬───────────────────────────────────┘
                          │
┌─────────────────────────▼───────────────────────────────────┐
│  INTERNAL (Trusted)                                         │
│  - SQLite storage, OpenAI API, local file output            │
└─────────────────────────────────────────────────────────────┘
```

### Inbound Data Validation

```python
# src/darch/validation.py
import re
import html

def sanitize_pr_text(text: str) -> str:
    """Sanitize PR title/body/comments before storage or LLM."""
    if not text:
        return ""
    # Remove potential script injection
    text = html.escape(text)
    # Limit length to prevent token abuse
    return text[:10000]

def validate_github_response(pr_data: dict) -> bool:
    """Validate structure of GitHub API response."""
    required_fields = ['number', 'title', 'state']
    return all(field in pr_data for field in required_fields)
```

### Token Handling

| Token | Storage | Scope Required | Notes |
|-------|---------|----------------|-------|
| `GITHUB_TOKEN` | `.env` file | `public_repo` only | Read-only access sufficient |
| `OPENAI_API_KEY` | `.env` file | N/A | Never logged |

### Token Security Best Practices

```python
# src/darch/security.py
import os
import re
from functools import wraps

# Patterns to redact from logs
REDACT_PATTERNS = [
    re.compile(r'ghp_[a-zA-Z0-9]{36}'),  # GitHub PAT
    re.compile(r'github_pat_[a-zA-Z0-9_]+'),  # GitHub fine-grained
    re.compile(r'sk-[a-zA-Z0-9]{48}'),  # OpenAI
    re.compile(r'sk-proj-[a-zA-Z0-9]+'),  # OpenAI project
]

def redact_secrets(text: str) -> str:
    """Remove tokens from log output."""
    for pattern in REDACT_PATTERNS:
        text = pattern.sub('[REDACTED]', text)
    return text

def load_token(env_var: str) -> str:
    """Securely load token from environment."""
    token = os.environ.get(env_var)
    if not token:
        raise EnvironmentError(f"{env_var} not set")
    # Basic validation
    if len(token) < 20:
        raise ValueError(f"{env_var} appears invalid (too short)")
    return token
```

### CLI Input Validation

```python
# src/darch/cli.py
import re
from urllib.parse import urlparse

GITHUB_REPO_PATTERN = re.compile(
    r'^[a-zA-Z0-9][-a-zA-Z0-9]*\/[a-zA-Z0-9._-]+$'
)

def validate_repo_identifier(repo: str) -> tuple[str, str]:
    """
    Validate and parse repo identifier.
    Accepts: 'owner/repo' or 'https://github.com/owner/repo'
    """
    # Handle URL format
    if repo.startswith('http'):
        parsed = urlparse(repo)
        if parsed.netloc != 'github.com':
            raise ValueError("Only github.com URLs supported")
        path = parsed.path.strip('/')
        # Remove .git suffix if present
        if path.endswith('.git'):
            path = path[:-4]
        repo = path

    # Validate format
    if not GITHUB_REPO_PATTERN.match(repo):
        raise ValueError(
            f"Invalid repo format: {repo}. "
            "Expected: owner/repo or https://github.com/owner/repo"
        )

    owner, name = repo.split('/')
    return owner, name
```

### Data Storage Security

| Data | Location | Permissions | Encryption |
|------|----------|-------------|------------|
| SQLite DB | `~/.darch/` | `600` (user only) | None (local only) |
| Exports | User-specified | Inherit parent | None |
| Cache | `~/.darch/cache/` | `600` | None |

```python
# src/darch/storage.py
import os
import stat

def secure_create_directory(path: str) -> None:
    """Create directory with restricted permissions."""
    os.makedirs(path, mode=0o700, exist_ok=True)

def secure_create_file(path: str) -> None:
    """Ensure file has restricted permissions."""
    if os.path.exists(path):
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)  # 600
```

### Logging Policy

```python
# src/darch/logging_config.py
import logging

class SecureFormatter(logging.Formatter):
    """Formatter that redacts sensitive information."""

    def format(self, record):
        original = super().format(record)
        return redact_secrets(original)

def configure_logging(level: str = "INFO"):
    handler = logging.StreamHandler()
    handler.setFormatter(SecureFormatter(
        '%(asctime)s | %(levelname)s | %(message)s'
    ))
    logging.root.addHandler(handler)
    logging.root.setLevel(level)
```

### Rate Limit Handling

```python
# src/darch/github_client.py
import time
from typing import Optional

class GitHubRateLimitHandler:
    """Handle GitHub API rate limits gracefully."""

    def __init__(self, client):
        self.client = client
        self.remaining: Optional[int] = None
        self.reset_time: Optional[float] = None

    def check_and_wait(self):
        """Wait if approaching rate limit."""
        if self.remaining is not None and self.remaining < 100:
            wait_time = max(0, self.reset_time - time.time())
            if wait_time > 0:
                logging.warning(
                    f"Rate limit low ({self.remaining}). "
                    f"Waiting {wait_time:.0f}s..."
                )
                time.sleep(wait_time + 1)

    def update_from_response(self, response):
        """Update limits from response headers."""
        self.remaining = int(
            response.headers.get('X-RateLimit-Remaining', 5000)
        )
        self.reset_time = float(
            response.headers.get('X-RateLimit-Reset', time.time() + 3600)
        )
```

### Security Checklist

- [ ] `.env` file in `.gitignore`
- [ ] GitHub token uses minimum required scope (`public_repo`)
- [ ] Tokens never appear in logs or error messages
- [ ] SQLite database readable only by owner
- [ ] CLI validates all repo inputs
- [ ] Rate limit errors handled gracefully
- [ ] No credentials stored in history (use `.env`, not CLI args)
