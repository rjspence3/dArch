import re
from typing import Dict, Any, List, Optional, Set
from dataclasses import dataclass

@dataclass
class ValidationResult:
    included: bool
    type: str # 'Decision' | 'Anti-Decision'
    constraint_level: str # 'L3' | 'L2' | 'L1' | 'L0'
    counterfactual_grade: str # 'Strong' | 'Weak' | 'None'
    failure_reason: Optional[str] = None
    evidence_quotes: List[str] = None

class DecisionValidator:
    """
    Validates and classifies extracted decision candidates using strict signal detection rules.
    """
    
    # Simple stopword list to improve keyword overlap detection
    STOPWORDS = {
        'the', 'a', 'an', 'and', 'or', 'but', 'if', 'then', 'else', 'when',
        'at', 'by', 'for', 'from', 'in', 'into', 'of', 'off', 'on', 'onto',
        'out', 'over', 'to', 'up', 'with', 'is', 'are', 'was', 'were', 'be',
        'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
        'would', 'should', 'can', 'could', 'must', 'might', 'may', 'this',
        'that', 'these', 'those', 'it', 'its', 'we', 'us', 'our', 'they',
        'them', 'their', 'not', 'no', 'only', 'just', 'so', 'very', 'much',
        'more', 'most', 'some', 'any', 'all', 'lgtm', 'looks', 'good'
    }

    # Synonym map for robust keyword matching (Case 14)
    SYNONYMS = {
        "desync": "determinism",
        "desyncs": "determinism",
        "nondeterministic": "determinism",
        "rounding": "floats",
        "float": "floats",
        "users": "user",
        "coop": "campaign",
        "schema": "serialization",
        "format": "serialization",
        "save": "serialization",
        "bitmask": "serialization",
        "packet": "network",
        "lag": "network",
        "sync": "determinism"
    }

    CIRCULAR_PHRASES = [
        "depends on it",
        "relies on it",
        "break the new logic",
        "invalidate the implementation",
        "change behavior",
        "cause confusion",
        "would break because", # Generic circularity
        "revert behavior"
    ]
    
    SOLID_INDICATORS = {
        "need", "must", "require", "required", "broke", "break", "fails", "failure",
        "prevent", "avoid", "critical", "security", "error", "bug", "crash",
        "desync", "unsafe", "leak", "leaking", "corruption", "corrupt",
        "risky", "risk", "design", "philosophy", "violate", "invariant", "sync",
        "performance", "determinism"
    }

    CONFLICT_MARKERS = {
        "disagree", "don't think", "dont think", "not sure", "bad idea", 
        "overkill", "too complex", "contradicts", "unnecessary"
    }

    GENERIC_MATCHES = {
        "engine", "system", "component", "module", "logic", "code", "implementation",
        "data", "value", "feature", "function", "method", "support", "project", 
        "refactor", "change", "update", "use", "using", "make"
    }

    def _normalize(self, text: str) -> str:
        if not text:
            return ""
        # Lowercase
        text = text.lower()
        # Remove markdown chars (simple)
        text = text.replace('*', '').replace('`', '').replace('_', '')
        # Remove massive whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        # Remove punctuation for keyword extraction purposes
        text = re.sub(r'[^\w\s]', '', text)
        return text

    def _extract_keywords(self, text: str) -> Set[str]:
        words = self._normalize(text).split()
        keywords = {w for w in words if w not in self.STOPWORDS and len(w) > 2}
        
        # Inject synonyms
        expanded = set(keywords)
        for k in keywords:
            if k in self.SYNONYMS:
                expanded.add(self.SYNONYMS[k])
        return expanded

    def validate(self, candidate: Dict[str, Any]) -> ValidationResult:
        # 1. Normalize Inputs
        raw_constraint = candidate.get("proposed_constraint", "")
        raw_counterfactual = candidate.get("proposed_counterfactual", "")
        raw_quotes = candidate.get("discussion_snippets", []) or []
        
        event_type = candidate.get("event_type", "open")
        title = candidate.get("title", "").lower()
        
        decision_type = "Decision"
        if event_type == "reverted" or "revert" in title:
            decision_type = "Anti-Decision"
        
        if event_type == "closed" or "reject" in title or "wontfix" in title:
            decision_type = "Anti-Decision"

        # 2. NoClosure Gate
        if event_type not in ("merged", "closed", "reverted"):
             return ValidationResult(
                included=False, 
                type=decision_type, 
                constraint_level="L0", 
                counterfactual_grade="None", 
                failure_reason="NoClosure"
            )
        
        # Soft Closure Check (Case 05)
        if event_type == "closed":
            is_definitive = False
            if "wontfix" in title or "reject" in title:
                is_definitive = True
            else:
                combined_text = (title + " " + " ".join(raw_quotes)).lower()
                if "maybe later" in combined_text or "don't have time" in combined_text:
                    return ValidationResult(
                        included=False, 
                        type=decision_type, 
                        constraint_level="L0", 
                        counterfactual_grade="None", 
                        failure_reason="NoDecision"
                    )

        # 3. Weak Counterfactual Check
        if len(raw_counterfactual.split()) < 5:
            return ValidationResult(
                included=False, 
                type=decision_type, 
                constraint_level="L2", 
                counterfactual_grade="Weak", 
                failure_reason="WeakCounterfactual"
            )
        
        weak_phrases = ["nicer", "cleaner", "readability", "tidy", "refactor loop"]
        normalized_cf = self._normalize(raw_counterfactual)
        for ph in weak_phrases:
            if ph in raw_counterfactual.lower() or ph in normalized_cf:
                 return ValidationResult(
                    included=False, 
                    type=decision_type, 
                    constraint_level="L2", 
                    counterfactual_grade="Weak", 
                    failure_reason="WeakCounterfactual"
                )

        # 4. Incoherent Check (Constraint ~= Counterfactual) (Case 23)
        constraint_keywords = self._extract_keywords(raw_constraint)
        counterfactual_keywords = self._extract_keywords(raw_counterfactual)
        
        # Jaccard Similarity
        intersection_kv = constraint_keywords.intersection(counterfactual_keywords)
        union_kv = constraint_keywords.union(counterfactual_keywords)
        if union_kv:
            similarity = len(intersection_kv) / len(union_kv)
            if similarity > 0.6:
                 return ValidationResult(
                    included=False, 
                    type=decision_type, 
                    constraint_level="L2", 
                    counterfactual_grade="Weak", 
                    failure_reason="Incoherent"
                )

        # 5. Evidence Checks
        if not raw_quotes:
             return ValidationResult(
                included=False, 
                type=decision_type, 
                constraint_level="L2", 
                counterfactual_grade="Weak", 
                failure_reason="NoEvidence"
            )

        quotes_text = " ".join([self._normalize(q) for q in raw_quotes])
        quotes_keywords = self._extract_keywords(quotes_text)
        
        # Conflict Check (Case 22)
        for q in raw_quotes:
            q_lower = q.lower()
            if any(m in q_lower for m in self.CONFLICT_MARKERS):
                 return ValidationResult(
                    included=False, 
                    type=decision_type, 
                    constraint_level="L2", 
                    counterfactual_grade="None", 
                    failure_reason="Ambiguous"
                )

        # Coverage Check
        const_intersection = constraint_keywords.intersection(quotes_keywords)
        # Filter out generic matches
        meaningful_const_intersection = {
            k for k in const_intersection if k not in self.GENERIC_MATCHES
        }
        const_covered = bool(meaningful_const_intersection)
        
        # Ensure we cover UNIQUE counterfactual keywords (Case 19 vs Case 02/20)
        # We only count CF coverage if it matches keywords NOT already in Constraint (Topic Nouns)
        unique_cf_keywords = counterfactual_keywords - constraint_keywords
        
        # If CF has no unique keywords (unlikely if strictly written), fallback to full CF
        if not unique_cf_keywords:
            unique_cf_keywords = counterfactual_keywords
            
        unique_cf_intersection = unique_cf_keywords.intersection(quotes_keywords)
        meaningful_unique_cf_intersection = {
            k for k in unique_cf_intersection if k not in self.GENERIC_MATCHES
        }
        unique_cf_covered = bool(meaningful_unique_cf_intersection)
        
        raw_cf_intersection = counterfactual_keywords.intersection(quotes_keywords)
        meaningful_raw_cf_intersection = {
            k for k in raw_cf_intersection if k not in self.GENERIC_MATCHES
        }
        raw_cf_covered = bool(meaningful_raw_cf_intersection)
        
        if not const_covered and not raw_cf_covered:
             return ValidationResult(
                included=False, 
                type=decision_type, 
                constraint_level="L2", 
                counterfactual_grade="Weak", 
                failure_reason="NoEvidence"
            )

        # 6. Counterfactual Grade & Motivation Check (Case 19, 20)
        grade = "Strong"
        
        if const_covered and not unique_cf_covered:
            # Matches Constraint but NOT Unique Counterfactual.
            # Check if we matched Shared CF keywords that are SOLID INDICATORS (Case 13)
            shared_support = counterfactual_keywords.intersection(quotes_keywords)
            has_solid_shared = any(k in self.SOLID_INDICATORS for k in shared_support)
            
            if has_solid_shared:
                grade = "Strong"
            else:
                grade = "Weak"
                # If only supporting topic (not solid), check for generic strong verbs (Case 20 vs 19)
                has_strong_indicator = any(v in quotes_text for v in self.SOLID_INDICATORS)
                if not has_strong_indicator:
                    # If only supporting constraint with weak/neutral language, reject as "Motivation only"
                    return ValidationResult(
                        included=False, 
                        type=decision_type, 
                        constraint_level="L2", 
                        counterfactual_grade="Weak", 
                        failure_reason="NoEvidence"
                    )

        # 7. CircularCounterfactual Detector
        extra_circular_phrases = self.CIRCULAR_PHRASES + ["code expects", "expects a", "expects it", "expecting it"]
        
        for phrase in extra_circular_phrases:
            if phrase in raw_counterfactual.lower():
                 return ValidationResult(
                    included=False, 
                    type=decision_type, 
                    constraint_level="L2", 
                    counterfactual_grade="Weak",
                    failure_reason="CircularCounterfactual"
                )
        
        input_subsystem = candidate.get("subsystem", "").lower()

        # 10. Strict Counterfactual Content Check
        # Must reference state corruption, determinism, serialization, or invariant violation
        # UNLESS the subsystem is strictly "UI" or "Docs" which we likely filter out anyway,
        # but for core logic, we strictly enforce this.
        
        strict_topics = {
            "corruption", "corrupt", "determinism", "deterministic", "desync", "sync",
            "serialization", "serialize", "serialized", "schema", "format", 
            "invariant", "violation", "violate", "safety", "thread", "race",
            "crash", "panic", "exception", "validation", "consistency", "state"
        }
        
        # Check if we have coverage of these topics in the CF or Constraints
        # The user specifically said "If Prevents (Counterfactual) does not reference..."
        
        # We use the expanded keywords from the CF
        cf_keywords = self._extract_keywords(raw_counterfactual)
        
        # Also check strict topics against the normalized text to catch words that might be filtered (though unlikely for these)
        normalized_cf = self._normalize(raw_counterfactual)
        
        has_strict_topic_kw = not cf_keywords.isdisjoint(strict_topics)
        has_strict_topic_text = any(t in normalized_cf for t in strict_topics)
        
        if not (has_strict_topic_kw or has_strict_topic_text):
             return ValidationResult(
                included=False, 
                type=decision_type, 
                constraint_level="L2", 
                counterfactual_grade="Weak", 
                failure_reason="WeakCounterfactualTopic"
            )

        # 8. Policy/Tuning/UX Gate
        ux_keywords = {"clarity", "confusing", "confusion", "user", "users", "balance", "damage", "nerf", "buff", "slower", "faster", "color", "button"}
        
        cf_words = set(normalized_cf.split())
        const_words = set(self._normalize(raw_constraint).split())
        
        if not cf_words.isdisjoint(ux_keywords) or not const_words.isdisjoint(ux_keywords):
               return ValidationResult(
                included=False, 
                type=decision_type, 
                constraint_level="L1", 
                counterfactual_grade="Weak",
                failure_reason="PolicyOrTuning"
            )
            
        # 9. Level Classification
        # Default to L1 (Local/Implementation Detail) - Rejected
        level = "L1"
        
        l3_keywords = {
            "network", "sync", "protocol", "lockstep", "determinism", "mod", "api", 
            "serialization", "schema", "compatibility", "version"
        }
        
        l2_keywords = {
            "dependency", "couple", "coupling", "interface", "integration", "breaking", 
            "migration", "storage", "persistence", "memory", "allocation", "threading", 
            "concurrency", "async", "lifecycle", "init", "shutdown", "event", "plugin", 
            "extension", "module", "system", "architecture", "structural", "pattern",
            "global", "state", "invariant"
        }
        
        expanded_cf_keywords = self._extract_keywords(raw_counterfactual)
        expanded_const_keywords = self._extract_keywords(raw_constraint)
        combined_keywords = expanded_cf_keywords.union(expanded_const_keywords)
        
        if not combined_keywords.isdisjoint(l3_keywords):
            level = "L3"
        elif not combined_keywords.isdisjoint(l2_keywords):
            level = "L2"
            
        # Strict Rejection of L1/L0
        if level in ("L0", "L1"):
             return ValidationResult(
                included=False, 
                type=decision_type, 
                constraint_level=level, 
                counterfactual_grade=grade,
                failure_reason="NotStructural"
            )

        return ValidationResult(
            included=True,
            type=decision_type,
            constraint_level=level,
            counterfactual_grade=grade,
            evidence_quotes=raw_quotes
        )
