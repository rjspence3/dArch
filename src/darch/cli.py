import typer
import logging
from pathlib import Path
from typing import Optional
from darch.config import load_config
from darch.storage.db import init_database, Database
from darch.github.fetchers import RepositoryFetcher
from darch.extraction.pipeline import ExtractionPipeline
from darch.output.markdown import generate_timeline
from darch.output.json_export import export_json
from darch.analysis.patterns import PatternAnalyzer

app = typer.Typer(
    name="darch",
    help="Decision Archaeology: Reconstruct decision timelines from public repositories"
)

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

@app.command()
def init(
    db_path: Optional[Path] = typer.Option(None, "--db", help="Database path"),
    force: bool = typer.Option(False, "--force", help="Overwrite existing database")
):
    """Initialize the database schema."""
    init_database(path=db_path, force=force)
    typer.echo("Database initialized.")

@app.command()
def fetch(
    repo: Optional[str] = typer.Argument(None, help="Repository in 'owner/repo' format. Defaults to config."),
    since: Optional[str] = typer.Option(None, "--since", help="Start date (YYYY-MM-DD)"),
    state: str = typer.Option("closed", "--state", help="PR state to fetch (all, open, closed)"),
):
    """Fetch PRs and issues from a GitHub repository."""
    config = load_config()
    repos_to_process = [repo] if repo else config.repositories

    if not repos_to_process:
        typer.echo("Error: No repository specified and no repositories in config.", err=True)
        raise typer.Exit(1)

    # Initialize DB connection
    db = Database()
    fetcher = RepositoryFetcher(db=db)
    
    for r in repos_to_process:
        typer.echo(f"Fetching data from {r}...")
        # 1. Fetch Metadata
        fetcher.fetch_repo_metadata(r)
        
        # 2. Fetch PRs
        fetcher.fetch_prs(r, state=state, since=since)
        typer.echo(f"Fetch complete for {r}.")

@app.command()
def extract(
    repo: Optional[str] = typer.Argument(None, help="Repository in 'owner/repo' format. Defaults to config."),
    limit: Optional[int] = typer.Option(None, "--limit", help="Limit number of PRs to process"),
):
    """Extract decisions from fetched data using LLM."""
    config = load_config()
    repos_to_process = [repo] if repo else config.repositories

    if not repos_to_process:
        typer.echo("Error: No repository specified and no repositories in config.", err=True)
        raise typer.Exit(1)
    
    db = Database()
    pipeline = ExtractionPipeline(db=db)

    for r in repos_to_process:
        typer.echo(f"Extracting decisions for {r}...")
        pipeline.run(r, limit=limit)
        typer.echo(f"Extraction complete for {r}.")

@app.command()
def timeline(
    repo: str = typer.Argument(..., help="Repository in 'owner/repo' format"),
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="Output file path"),
    json: bool = typer.Option(False, "--json", help="Export as JSON instead of Markdown")
):
    """Generate a timeline of decisions."""
    config = load_config()
    output_dir = Path(config.output.directory)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    if json:
        out_path = output or output_dir / f"{repo.replace('/', '_')}.json"
        export_json(repo, out_path)
    else:
        out_path = output or output_dir / f"{repo.replace('/', '_')}_timeline.md"
        generate_timeline(repo, out_path)
    
    typer.echo(f"Output written to {out_path}")

@app.command()
def compare(
    repos: list[str] = typer.Argument(..., help="Repositories to compare (2+)"),
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="Output file path")
):
    """Compare patterns across multiple repositories."""
    if len(repos) < 2:
        typer.echo("Error: Need at least 2 repositories to compare", err=True)
        raise typer.Exit(1)
        
    db = Database()
    analyzer = PatternAnalyzer(db)
    result = analyzer.compare_repos(repos, output_path=output)
    
    if output:
        typer.echo(f"Comparison written to {output}")
    else:
        typer.echo(result)

@app.command()
def status(
    repo: Optional[str] = typer.Option(None, "--repo", help="Filter by repository")
):
    """Show status of fetched data and extractions."""
    db = Database()
    analyzer = PatternAnalyzer(db)
    typer.echo(analyzer.get_status(repo))

if __name__ == "__main__":
    app()
