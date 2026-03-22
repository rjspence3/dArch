from typing import List, Dict

# Simple keyword mappings for MVP
# In V2, this could be LLM-based or more sophisticated
PATTERN_KEYWORDS = {
    "maintenance_veto": ["maintenance", "burden", "complexity", "debt", "too complex"],
    "scope_lock": ["scope", "mission", "goal", "vision", "roadmap", "out of scope"],
    "performance_risk": ["performance", "speed", "latency", "memory", "overhead", "slow"],
    "cohesion_check": ["bloat", "monolith", "separation", "concern", "split"],
    "philosophy_lock": ["philosophy", "idiomatic", "paradigm", "pattern"]
}

def classify_patterns(constraint: str, reasoning: str) -> List[str]:
    """Classify constraint into patterns."""
    text = (constraint + " " + reasoning).lower()
    patterns = []
    
    for pattern, keywords in PATTERN_KEYWORDS.items():
        if any(k in text for k in keywords):
            patterns.append(pattern)
            
    return patterns
