import json
from jinja2 import Environment, FileSystemLoader
from pathlib import Path

def main():
    base_dir = Path("artifact")
    data_dir = base_dir / "data"
    output_dir = base_dir / "output"
    templates_dir = base_dir / "templates"
    
    # Ensure output directory exists
    output_dir.mkdir(parents=True, exist_ok=True)

    env = Environment(loader=FileSystemLoader(str(templates_dir)))
    template = env.get_template("report.html.jinja")

    # Load Comparison Data
    comparison_file = data_dir / "comparison.json"
    if comparison_file.exists():
        with open(comparison_file) as f:
            comparison = json.load(f)
    else:
        comparison = {"labels": [], "percentages": []}

    # Load Repo Data
    # Defined order
    repo_names = ["openra", "godot", "luanti", "supertuxkart", "openmw"]
    repos = []
    for name in repo_names:
        fpath = data_dir / f"{name}.json"
        if fpath.exists():
            with open(fpath) as f:
                repos.append(json.load(f))
        else:
            print(f"Skipping {name}, no data found.")

    # Render Report
    html = template.render(
        comparison=comparison,
        repos=repos
    )

    output_file = output_dir / "decision-archaeology.html"
    output_file.write_text(html)
    print(f"✔ Artifact generated at {output_file}")

    # Render Index
    index_template = env.get_template("index.html.jinja")
    index_html = index_template.render()
    
    index_file = output_dir / "index.html"
    index_file.write_text(index_html)
    print(f"✔ Index generated at {index_file}")

if __name__ == "__main__":
    main()
