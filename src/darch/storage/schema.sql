-- schema.sql

-- Repositories being analyzed
CREATE TABLE IF NOT EXISTS repositories (
    id TEXT PRIMARY KEY,        -- "owner/repo"
    owner TEXT NOT NULL,
    name TEXT NOT NULL,
    default_branch TEXT,
    fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    pr_count INTEGER,
    issue_count INTEGER
);

-- Pull requests (closed, merged, or reverted)
CREATE TABLE IF NOT EXISTS pull_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    repo_id TEXT NOT NULL REFERENCES repositories(id),
    number INTEGER NOT NULL,
    title TEXT,
    body TEXT,
    state TEXT CHECK(state IN ('merged', 'closed', 'open')),
    was_reverted BOOLEAN DEFAULT FALSE,
    revert_pr_number INTEGER,
    created_at TIMESTAMP,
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
CREATE TABLE IF NOT EXISTS pr_comments (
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
CREATE TABLE IF NOT EXISTS issues (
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
CREATE TABLE IF NOT EXISTS issue_comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    issue_id INTEGER NOT NULL REFERENCES issues(id),
    comment_id INTEGER,
    author TEXT NOT NULL,
    body TEXT,
    created_at TIMESTAMP,
    UNIQUE(issue_id, comment_id)
);

-- Extracted decisions
CREATE TABLE IF NOT EXISTS decisions (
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
    inclusion_justification TEXT, -- Which selection rule was satisfied
    constraint_test TEXT,       -- What future design path is blocked
    constraint_class TEXT,      -- Normalized constraint class (Phase 3)
    date TIMESTAMP,
    extracted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Decision pattern tags (many-to-many)
CREATE TABLE IF NOT EXISTS decision_patterns (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    decision_id TEXT NOT NULL REFERENCES decisions(id),
    pattern_tag TEXT NOT NULL,  -- e.g., "maintenance_veto", "scope_lock"
    UNIQUE(decision_id, pattern_tag)
);

-- Links between decisions (references, supersedes, contradicts)
CREATE TABLE IF NOT EXISTS decision_links (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_decision TEXT NOT NULL REFERENCES decisions(id),
    to_decision TEXT NOT NULL REFERENCES decisions(id),
    link_type TEXT CHECK(link_type IN ('references', 'supersedes', 'contradicts', 'enables')),
    confidence REAL,
    UNIQUE(from_decision, to_decision, link_type)
);

-- Cross-project pattern instances (for comparison)
CREATE TABLE IF NOT EXISTS pattern_instances (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pattern_tag TEXT NOT NULL,
    repo_id TEXT NOT NULL REFERENCES repositories(id),
    decision_id TEXT NOT NULL REFERENCES decisions(id),
    similarity_score REAL,      -- How closely matches the archetype
    notes TEXT
);

-- Indexes for common queries
CREATE INDEX IF NOT EXISTS idx_pr_repo_state ON pull_requests(repo_id, state);
CREATE INDEX IF NOT EXISTS idx_pr_closed_at ON pull_requests(closed_at);
CREATE INDEX IF NOT EXISTS idx_decisions_repo ON decisions(repo_id);
CREATE INDEX IF NOT EXISTS idx_decisions_type ON decisions(type);
CREATE INDEX IF NOT EXISTS idx_decisions_pattern ON decision_patterns(pattern_tag);
CREATE INDEX IF NOT EXISTS idx_pattern_instances ON pattern_instances(pattern_tag, repo_id);
