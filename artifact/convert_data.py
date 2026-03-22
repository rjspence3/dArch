import json
import re
from pathlib import Path

def parse_comparison_table(md_content):
    """Parses constraint classes and percentages from comparison.md table."""
    labels = []
    percentages = []
    
    # Look for lines like: | Constraint Class | % Projects | ...
    # And data lines: | State Validity / Lifecycle Integrity | 80% | ...
    
    lines = md_content.splitlines()
    table_started = False
    
    for line in lines:
        if "| Constraint Class | % Projects |" in line:
            table_started = True
            continue
        if table_started and line.strip().startswith("|-"):
            continue
        if table_started and line.strip().startswith("|"):
            parts = [p.strip() for p in line.split("|") if p.strip()]
            if len(parts) >= 2:
                class_name = parts[0]
                pct_str = parts[1].replace("%", "")
                try:
                    pct = int(pct_str)
                    labels.append(class_name)
                    percentages.append(pct)
                except ValueError:
                    pass
        if table_started and not line.strip().startswith("|") and line.strip():
             # potential end of table
             pass
             
    return {"labels": labels, "percentages": percentages}

def parse_timeline(md_content, repo_name):
    """Parses structural constraints from a timeline markdown file."""
    constraints = []
    
    # Split by decision blocks (usually separated by ---)
    # But regex is safer for finding the specific structure
    
    # Pattern to match:
    # ### [Class] Title
    # ...
    # **Type:** ...
    # **Date:** ...
    # **Subsystem:** ...
    # **Constraint:** or **Counterfactual:** ...
    # **Evidence:** ...
    
    # Since the structure is markdown, let's iterate line by line to build objects
    
    lines = md_content.splitlines()
    current_constraint = {}
    
    for i, line in enumerate(lines):
        line = line.strip()
        
        # Header: ### [Class] Title
        match_header = re.match(r"^### \[(.*?)\] (.*)", line)
        if match_header:
            # Save previous if exists
            if current_constraint:
                constraints.append(current_constraint)
            
            c_class = match_header.group(1)
            c_title = match_header.group(2)
            current_constraint = {
                "class": c_class,
                "constraint": c_title, # Using title as the main "constraint" text for the card
                "subsystem": "Unknown",
                "counterfactual": "",
                "evidence": "",
                "type": "Decision" # Default
            }
            continue

        if not current_constraint:
            continue
            
        # Fields
        if line.startswith("**Subsystem:**"):
            current_constraint["subsystem"] = line.split("**Subsystem:**")[1].strip()
        elif line.startswith("**Counterfactual:**"):
             current_constraint["counterfactual"] = line.split("**Counterfactual:**")[1].strip()
        elif line.startswith("**Evidence:**"):
             # Sometimes evidence is quoted
             ev = line.split("**Evidence:**")[1].strip()
             current_constraint["evidence"] = ev.strip('"')
        elif line.startswith("**Type:**"):
             current_constraint["type"] = line.split("**Type:**")[1].strip()
    
    # Append last one
    if current_constraint:
        constraints.append(current_constraint)
        
    return {"name": repo_name, "constraints": constraints}


def main():
    base_dir = Path(".")
    output_dir = base_dir / "output"
    artifact_data_dir = base_dir / "artifact/data"
    artifact_data_dir.mkdir(parents=True, exist_ok=True)
    
    # 1. Comparison
    comp_file = output_dir / "comparison.md"
    if comp_file.exists():
        data = parse_comparison_table(comp_file.read_text())
        (artifact_data_dir / "comparison.json").write_text(json.dumps(data, indent=2))
        print(f"Generated comparison.json with {len(data['labels'])} classes")
    else:
        print("Warning: comparison.md not found")

    # 2. Timelines
    # Map of filename suffix -> simple name
    sources = [
        ("OpenRA_OpenRA_timeline.md", "OpenRA"),
        ("godotengine_godot_timeline.md", "Godot"),
        ("luanti-org_luanti_timeline.md", "Luanti"),
        ("supertuxkart_stk-code_timeline.md", "SuperTuxKart"),
        ("OpenMW_openmw_timeline.md", "OpenMW")
    ]
    
    for filename, display_name in sources:
        fpath = output_dir / filename
        if fpath.exists():
            data = parse_timeline(fpath.read_text(), display_name)
            # Normalize filename for json
            json_name = display_name.lower()
            (artifact_data_dir / f"{json_name}.json").write_text(json.dumps(data, indent=2))
            print(f"Generated {json_name}.json with {len(data['constraints'])} constraints")
        else:
            print(f"Warning: {filename} not found")

if __name__ == "__main__":
    main()
