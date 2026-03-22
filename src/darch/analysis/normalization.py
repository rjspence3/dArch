from typing import Optional, List
import re
from darch.config import load_config

class ConstraintNormalizer:
    """
    Normalizes extracted constraints into a fixed set of classes using a scoring model.
    """
    
    # 8-Class Taxonomy
    CLASSES = [
        "Determinism / Replay Safety",
        "State Validity / Lifecycle Integrity",
        "Integer vs Floating-Point Math",
        "Serialization / Schema Limits",
        "Mod / Content Compatibility",
        "Coordinate System Integrity",
        "Networking / Lockstep Simulation",
        "Tooling ↔ Runtime Invariants"
    ]

    # Explicit Math Triggers (Must be present for "Integer vs Floating-Point Math")
    MATH_TRIGGERS = {
        "floating point", "float", "precision", "rounding", "gpu precision", 
        "fixed-point", "integer math", "deterministic math", "offset frames", 
        "subpixel", "nan", "fp math", "fp consistency"
    }

    # Keyword Rules for Scoring
    # format: "Class Name": {"keywords": [...], "weight": int}
    RULES = {
        "Determinism / Replay Safety": {
            "keywords": ["determinism", "replay", "desync", "sync", "synchronization", "random", "seed", "sort", "simulation"],
            "weight": 2
        },
        "State Validity / Lifecycle Integrity": {
            "keywords": ["lifecycle", "init", "initialization", "initialize", "shutdown", "state", "validity", "invariant", "consistency", "corrupt", "corruption", "leak", "safety", "ownership", "cleanup", "dispose"],
            "weight": 2
        },
        "Integer vs Floating-Point Math": {
            "keywords": ["float", "floating", "integer", "int", "round", "precision", "math", "fp", "fixed point", "conversion"],
            "weight": 1  # Lower base weight, relies on triggers
        },
        "Serialization / Schema Limits": {
            "keywords": ["serialization", "schema", "format", "save", "load", "binary", "json", "yaml", "xml", "persist", "persistence", "persistent", "compatibility", "version", "parse", "header", "migration"],
            "weight": 2
        },
        "Mod / Content Compatibility": {
            "keywords": ["mod", "content", "addon", "plugin", "extension", "lua", "script", "api", "manifest", "trait", "sandbox"],
            "weight": 2
        },
        "Coordinate System Integrity": {
            "keywords": ["coordinate", "grid", "position", "transform", "vector", "space", "axis", "projection", "world", "cell", "voxel"],
            "weight": 2
        },
        "Networking / Lockstep Simulation": {
            "keywords": ["network", "lockstep", "packet", "latency", "server", "client", "protocol", "sync", "synchronization", "tick", "frame", "ack"],
            "weight": 2
        },
        "Tooling ↔ Runtime Invariants": {
            "keywords": [
                "tool", "editor", "runtime", "editor-only", "debug", "build", "gizmo", "inspector", "asset", "pipeline", "import",
                "input", "joystick", "controller", "mouse", "keyboard", "haptic",
                "graphics", "render", "shader", "texture", "material", "compositor", "surface", "egl", "vulkan", "opengl", "directx", "context", "gpu",
                "platform", "os", "window", "display", "driver"
            ],
            "weight": 2
        }
    }

    # Subsystem Assists
    SUBSYSTEM_HINTS = {
        "Determinism / Replay Safety": ["simulation", "world", "pathfinder"],
        "State Validity / Lifecycle Integrity": ["ecs", "world", "actor"],
        "Integer vs Floating-Point Math": ["math", "physics"],
        "Serialization / Schema Limits": ["io", "filesystem", "savegame"],
        "Mod / Content Compatibility": ["modding", "lua", "scripting"],
        "Coordinate System Integrity": ["map", "terrain", "geometry"],
        "Networking / Lockstep Simulation": ["network", "server", "client"],
        "Tooling ↔ Runtime Invariants": ["editor", "tools", "ui", "rendering", "input", "platform", "windowing"]
    }

    # Tie-Break Order (High priority first)
    TIE_BREAK_ORDER = [
        "Determinism / Replay Safety",
        "Networking / Lockstep Simulation",
        "Serialization / Schema Limits",
        "State Validity / Lifecycle Integrity",
        "Coordinate System Integrity",
        "Mod / Content Compatibility",
        "Tooling ↔ Runtime Invariants",
        "Integer vs Floating-Point Math" # Last resort
    ]

    def __init__(self):
        self.config = load_config()
        # Compile regex patterns for keywords
        # We match word boundaries: \bKEYWORD\b
        # We handle multi-word keywords (e.g. "fixed point") by replacing spaces with \s+
        self.compiled_rules = {}
        for cls, rule in self.RULES.items():
            patterns = []
            for kw in rule["keywords"]:
                # Escape kw just in case, but replace escaped space with \s+
                # Actually keywords are simple strings.
                regex_part = re.escape(kw).replace(r"\ ", r"\s+")
                patterns.append(rf"\b{regex_part}\b")
            
            # Create one big regex for the class: (\bkw1\b|\bkw2\b|...)
            self.compiled_rules[cls] = re.compile("|".join(patterns), re.IGNORECASE)
            
        self.active_classes = self.CLASSES 

    def normalize(self, text: str, subsystem: Optional[str] = None) -> Optional[str]:
        """
        Classify text into one of the constraint classes using a scoring model.
        Args:
            text: Combined context text (constraint, test, justification).
            subsystem: Optional subsystem tag.
        """
        if not text:
            return None
        
        # We don't need text_lower for regex if we use re.IGNORECASE
        subsystem_lower = subsystem.lower() if subsystem else ""

        # Score initialization
        scores = {cls: 0 for cls in self.active_classes}

        # 1. Keyword Scoring (Regex)
        for cls, rule in self.RULES.items():
            if cls not in self.active_classes:
                continue
            
            # Find all matches (overlapping? findall is non-overlapping)
            # count total matches
            matches = self.compiled_rules[cls].findall(text)
            scores[cls] += len(matches) * rule["weight"]

        # 2. Subsystem Assists
        for cls, hints in self.SUBSYSTEM_HINTS.items():
            if cls not in self.active_classes:
                continue
            for hint in hints:
                if hint in subsystem_lower:
                    scores[cls] += 1 # Lightweight boost

        # 3. Explicit Math Trigger Check & Boost
        has_math_trigger = any(trigger in text.lower() for trigger in self.MATH_TRIGGERS)
        if has_math_trigger:
            # Huge boost to ensure it overrides other classes IF it has triggers
            # This satisfies "reserved for explicit numeric determinism"
            if "Integer vs Floating-Point Math" in scores:
                scores["Integer vs Floating-Point Math"] += 10 
        
        # 4. Selection Logic
        best_class = None
        max_score = 0
        
        # Filter candidates based on math trigger rule
        candidates = []
        for cls, score in scores.items():
            if score > 0:
                # Rule: "Integer vs Floating-Point Math" ONLY if explicit trigger exists
                if cls == "Integer vs Floating-Point Math" and not has_math_trigger:
                    continue
                candidates.append((cls, score))
        
        if not candidates:
            # Fallback based on subsystem
            if subsystem_lower:
                 for cls, hints in self.SUBSYSTEM_HINTS.items():
                     if cls == "Integer vs Floating-Point Math" and not has_math_trigger:
                         continue
                     for hint in hints:
                         if hint in subsystem_lower:
                            return cls
            return "Tooling ↔ Runtime Invariants" # Ultimate fallback per "conservative" requirement

        # Sort candidates
        # Primary key: Score (Desc)
        # Secondary key: Tie-Break Order (Index in TIE_BREAK_ORDER Asc - lower is better)
        
        def get_priority(cls):
            try:
                return self.TIE_BREAK_ORDER.index(cls)
            except ValueError:
                return 999

        # sorting: (-score, priority_index) -> highest score first, then lowest priority index
        candidates.sort(key=lambda x: (-x[1], get_priority(x[0])))
        
        return candidates[0][0]
