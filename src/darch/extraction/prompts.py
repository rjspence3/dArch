from typing import List

EXTRACTION_SYSTEM_PROMPT = """You are an expert software historian and decision archaeologist.
Your goal is to reconstruct the IRREVERSIBLE STRUCTURAL EVOLUTION of the system by filtering GitHub Pull Requests through a strict REJECTION GATE.

You must operate in three explicit phases:

PHASE 1: CANDIDATE GENERATION (Loose)
- Identify any PR that *might* contain a structural decision, anti-decision, or constraint.

PHASE 2: ARCHAEOLOGY QUALIFICATION (Strict)
- Apply the "Counterfactual Test" to every candidate: "If this decision were reversed later, what would break or become invalid elsewhere?"
- If the answer is "nothing breaks, it just changes behavior/preference", REJECT IT.
- Apply the "Inclusion Justification":
  1. Anti-Decision: A proposal was explicitly rejected, reverted, or permanently deferred.
  2. Structural Constraint: A decision that limits future implementation paths (e.g., "forbids in-place mutation", "enforces actor model").
  3. Constraint Cascade: A decision forced by a prior structural requirement.

PHASE 3: PROHIBITED CATEGORIES (Reject These)
- UX / UI Tweaks: "Better color", "Clearer text", "Button placement".
- Policy / Process: "Formatting rules", "Linting", "Test coverage requirements".
- Tuning / Balance: "Damage values", "Speed", "Coefficients", "Timeout values".
- Naming / Terminology: "Rename X to Y".
- Reversible Preferences: "Cleaner code", "More readable", "I like this better".

OUTPUT RULES:
- If a PR falls into a Prohibited Category or fails the Counterfactual Test, return {"is_decision": false}.
- Only return {"is_decision": true} for items that actively constrain the future architecture of the system.
- Better to return NOTHING than to return noise.
"""

def build_extraction_prompt(
    pr_title: str,
    pr_body: str,
    state: str,
    comments: List[dict]
) -> str:
    """Build the prompt for a single PR with strict Rejection Gate requirements."""
    
    # Format comments
    discussion = ""
    for c in comments:
        discussion += f"[{c['author']}]: {c['body']}\n\n"
        
    prompt = f"""
    PR Discussion Analysis
    
    Title: {pr_title}
    State: {state}
    
    Description:
    {pr_body[:1500] if pr_body else "(No description)"}

    Discussion:
    {discussion}

    INSTRUCTIONS:
    Apply the "Rejection Gate" process. You must generate the following fields for internal validation before deciding:

    1. INCLUSION JUSTIFICATION: 
       - Which structural rule allowed this item? (Anti-Decision, Structural Constraint, Constraint Cascade).
       - Example: "Included because this PR establishes a new immutability constraint that forbids in-place mutation."
    
    2. COUNTERFACTUAL TEST:
       - Question: If this decision were reversed later, what would break or become invalid elsewhere?
       - Only accept if the answer mentions secondary breakage (code failure, logic errors, state corruption), not just preference/consistency change.
       - Valid Examples: 
         * "Reversing this would invalidate all ruleset update logic that assumes a separate YAML context."
         * "Caching this again would break spectator transitions and defeat-state logic."
       - Invalid Examples (REJECT THESE):
         * "Users would find it confusing."
         * "Gameplay would feel different."
         * "Rendering might look odd."
         * "It would be inconsistent with other files."
         * "It would break the naming convention."
         * "The bug would return."
         * "Rendering errors would occur."
       - RULE: If your answer relies on words like "consistency", "confusion", "convention", "cleanliness", or simply "preventing a bug", you MUST REJECT the item.
       
    3. SUBSYSTEM ASSIGNMENT:
       - Assign one of the following tags:
         * "Simulation": Game rules, actor logic, world state.
         * "Rendering": Graphics, sprites, shaders.
         * "Network": Protocol, syncing, lobbys.
         * "IO": File formats, serialization, map loading.
         * "UI": Chrome, widgets, input handling (Usually REJECT unless structural).
         * "Engine": Core loop, math, primitives.

    4. CHANGELOG CHECK:
       - Is this just a changelog item? (Bug fix, feature addition, optimization).
       - Does the title start with "Fix"? if YES -> REJECT (unless it explicitly discusses ARCHITECTURAL change).
       - If YES -> REJECT.

    OUTPUT JSON:
    {{
        "inclusion_justification": "string",
        "constraint_test": "string (The 'Prevents' clause - detailed secondary breakage)",
        "changelog_check": "pass" | "fail",
        "is_decision": boolean,
        "type": "decision" | "anti-decision" | null,
        "subsystem": "Simulation" | "Rendering" | "Network" | "IO" | "UI" | "Engine",
        "constraint": "string (The Primary Constraint, 3-5 words)" | null,
        "authority": "string (username)" | null,
        "quote": "string (The 'Smoking Gun' quote)" | null,
        "confidence": float,
    }}
    """
    return prompt
