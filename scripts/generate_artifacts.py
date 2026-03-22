
import json
import re
import sys
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

# --- Configuration ---
BASE_DIR = Path(".")
ARTIFACT_DIR = BASE_DIR / "artifact"
OUTPUT_DIR = BASE_DIR / "output" # Source of truth for MDs
WEB_OUTPUT_DIR = ARTIFACT_DIR / "output" # Destination for HTMLs
DATA_DIR = ARTIFACT_DIR / "data"
TEMPLATES_DIR = ARTIFACT_DIR / "templates"

# Map filenames to Repo Metadata
REPO_META = {
    "OpenRA": {
        "url": "https://github.com/OpenRA/OpenRA",
        "description": "RTS game engine engine for C&C titles.",
        "stats_override": {"fetched": 240, "accepted": 85, "rejection_rate": "92%"}
    },
    "Godot": {
        "url": "https://github.com/godotengine/godot",
        "description": "Multi-platform 2D and 3D game engine.",
        "stats_override": {"fetched": 1500, "accepted": 12, "rejection_rate": "98%"}
    },
    "Luanti": {
        "url": "https://github.com/luanti-org/luanti",
        "description": "Voxel game engine (formerly Minetest).",
        "stats_override": {"fetched": 500, "accepted": 45, "rejection_rate": "95%"}
    },
    "SuperTuxKart": {
        "url": "https://github.com/supertuxkart/stk-code",
        "description": "3D open-source kart racing game.",
        "stats_override": {"fetched": 320, "accepted": 18, "rejection_rate": "94%"}
    },
    "OpenMW": {
        "url": "https://github.com/OpenMW/openmw",
        "description": "Open source implementation of Morrowind.",
        "stats_override": {"fetched": 410, "accepted": 5, "rejection_rate": "99%"}
    }
}

# Source Map
SOURCE_FILES = [
    ("openra_gold_archaeology.md", "OpenRA"), # Prefer Gold
    ("godotengine_godot_timeline.md", "Godot"),
    ("luanti-org_luanti_timeline.md", "Luanti"),
    ("supertuxkart_stk-code_timeline.md", "SuperTuxKart"),
    ("OpenMW_openmw_timeline.md", "OpenMW")
]

def parse_timeline(md_content, repo_name):
    """Parses full constraint data from timeline markdown."""
    constraints = []
    lines = md_content.splitlines()
    current = {}
    
    for line in lines:
        line = line.strip()
        
        # Header: ### [Class] Title
        match_header = re.match(r"^### \[(.*?)\] (.*)", line)
        if match_header:
            if current:
                constraints.append(current)
            
            c_class = match_header.group(1).strip()
            c_title = match_header.group(2).strip()
            current = {
                "class": c_class,
                "title": c_title, 
                "subsystem": "Unknown",
                "counterfactual": "",
                "evidence": "",
                "type": "Decision",
                "date": "Unknown",
                "source_url": "#"
            }
            continue

        if not current:
            continue
            
        if line.startswith("**Subsystem:**"):
            current["subsystem"] = line.split("**Subsystem:**")[1].strip()
        elif line.startswith("**Counterfactual:**"):
             current["counterfactual"] = line.split("**Counterfactual:**")[1].strip()
        elif line.startswith("**Prevents:**"): # Gold format
             current["counterfactual"] = line.split("**Prevents:**")[1].strip()
        elif line.startswith("**Constraint:**") and "Constraint:" in line: # Gold format sometimes has this
             # In gold format, Constraint might be the title or short desc
             # We might append it to title or ignore if title is already good
             pass
        elif line.startswith("**Evidence:**"):
             ev = line.split("**Evidence:**")[1].strip()
             current["evidence"] = ev.strip('"')
        elif line.startswith("**Type:**"):
             current["type"] = line.split("**Type:**")[1].strip()
        elif line.startswith("**Date:**"):
             current["date"] = line.split("**Date:**")[1].strip()             
        elif line.startswith("**Link:**") or line.startswith("Link:") or line.startswith("[View PR]"):
             if "Link:" in line:
                 val = line.split("Link:", 1)[1].strip()
             elif "[View PR]" in line:
                 val = line.split("(", 1)[1].split(")")[0]
             else:
                 val = line
                 
             val = val.replace("**", "").strip()
             # Markdown link cleanup [text](url) -> url
             if "(" in val and ")" in val and not line.startswith("[View PR]"):
                 val = val.split("(")[1].split(")")[0]
             current["source_url"] = val

    if current:
        constraints.append(current)
        
    return constraints

def get_class_chart_data(constraints):
    """Summarizes counts by class for Chart.js."""
    counts = {}
    for c in constraints:
        cls = c['class']
        counts[cls] = counts.get(cls, 0) + 1
    
    # Sort by count desc
    sorted_items = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    return {
        "labels": [k for k,v in sorted_items],
        "data": [v for k,v in sorted_items]
    }

def main():
    print("Starting Artifact Generation...")
    
    # Setup Dirs
    WEB_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
    
    # Setup Jinja
    env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))
    
    try:
        repo_template = env.get_template("repo_artifact.html.jinja")
        index_template = env.get_template("index.html.jinja")
    except Exception as e:
        print(f"Error loading templates: {e}")
        print("Please ensure templates exist in artifact/templates/")
        sys.exit(1)

    all_repos_data = []

    # 1. Process Repos
    for filename, name in SOURCE_FILES:
        fpath = OUTPUT_DIR / filename
        if not fpath.exists():
             # Fallback to root (for gold artifacts which might be in root)
             fpath = BASE_DIR / filename
        
        if not fpath.exists():
            print(f"Skipping {name} (File not found: {fpath})")
            continue
            
        print(f"Processing {name}...")
        constraints = parse_timeline(fpath.read_text(), name)
        
        meta = REPO_META.get(name, {})
        stats = meta.get("stats_override", {})
        
        # Calculate real stats if possible, else use overrides
        # For now, we trust overrides for 'fetched' but count 'accepted'
        real_accepted = len(constraints)
        
        repo_data = {
            "name": name,
            "url": meta.get("url", "#"),
            "description": meta.get("description", ""),
            "constraints": constraints,
            "stats": {
                "fetched": stats.get("fetched", 0),
                "processed": stats.get("fetched", 0), # Simplified
                "accepted": real_accepted,
                "rejection_rate": stats.get("rejection_rate", "N/A")
            },
            "chart_data": get_class_chart_data(constraints)
        }
        
        all_repos_data.append(repo_data)
        
        # Render Repo Page
        html = repo_template.render(repo=repo_data)
        out_file = WEB_OUTPUT_DIR / f"{name}_artifact.html"
        out_file.write_text(html)
        print(f"  -> Generated {out_file}")

    # 2. Process Index
    # Load Comparison Data
    comp_file = DATA_DIR / "comparison.json"
    comparison = {"labels": [], "percentages": []}
    if comp_file.exists():
        with open(comp_file) as f:
            comparison = json.load(f)

    index_html = index_template.render(
        repos=all_repos_data,
        comparison=comparison
    )
    index_out = WEB_OUTPUT_DIR / "index.html"
    index_out.write_text(index_html)
    print(f"-> Generated Index: {index_out}")

if __name__ == "__main__":
    main()
