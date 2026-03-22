# dArch — Decision Archaeology

> Reconstruct architectural decision timelines from public GitHub history using AI-powered extraction.

dArch crawls a GitHub repository's commit history, issues, and PRs, then uses LLMs to extract and classify architectural decisions — surfacing the *why* behind the code, not just the *what*.

## Features

- **ADR Extraction** — Automatically identifies Architectural Decision Records from commit messages, PR descriptions, and issue threads
- **Decision Timeline** — Chronological view of how architecture evolved, with linked evidence
- **Case Study Output** — Generates structured Markdown reports suitable for documentation or onboarding
- **CLI Interface** — Simple four-command workflow: init → fetch → extract → timeline
- **Local SQLite Storage** — All data stored locally; no cloud sync

## Tech Stack

| Component | Technology |
|-----------|-----------|
| CLI | Python, Typer, Rich |
| AI Extraction | OpenAI GPT-4 (via DSPy signatures) |
| Data | SQLite, Pydantic |
| GitHub API | httpx + token auth |

## Installation

```bash
# Clone and install in editable mode
git clone https://github.com/rjspence3/dArch.git
cd dArch
pip install -e .
```

## Quick Start

```bash
# 1. Set up credentials
cp .env.example .env
# Add your GITHUB_TOKEN and OPENAI_API_KEY

# 2. Initialize the local database
darch init

# 3. Fetch data for a repository
darch fetch owner/repo

# 4. Extract architectural decisions
darch extract owner/repo

# 5. Generate a timeline report
darch timeline owner/repo
```

## Configuration

Copy `.env.example` to `.env` and fill in:

```env
GITHUB_TOKEN=your_github_token     # public_repo scope is sufficient
OPENAI_API_KEY=your_openai_key
```

Customize `config.yaml` to set rate limits, retry behavior, and default repositories.

## Example Output

dArch was used to analyze [OpenRA](https://github.com/OpenRA/OpenRA) — reconstructing 10+ years of engine architecture decisions. See [`openra_case_study.md`](openra_case_study.md) for the full report.

## Project Structure

```
.
├── src/darch/
│   ├── cli.py          # Typer CLI commands
│   ├── fetcher.py      # GitHub API client
│   ├── extractor.py    # LLM-powered decision extraction
│   └── timeline.py     # Report generator
├── tests/
├── .env.example
└── config.yaml
```

## Status

Active development. Core pipeline is functional; export formats and UI are on the roadmap.
