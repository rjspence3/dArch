import pytest
from darch.extraction.validator import DecisionValidator

@pytest.fixture
def validator():
    return DecisionValidator()

def make_candidate(constraint, counterfactual, quotes, event_type="merged", title="Refactor"):
    return {
        "title": title,
        "event_type": event_type,
        "proposed_constraint": constraint,
        "proposed_counterfactual": counterfactual,
        "discussion_snippets": quotes
    }

def test_quote_supports_motivation_only(validator):
    """
    Test Case 1: Quote supports motivation (nice to have, readability) 
    but not the claimed structural constraint.
    """
    candidate = make_candidate(
        constraint="Render loop must run on main thread to avoid race conditions",
        counterfactual="Running on worker thread causes race conditions",
        # Quotes match "motivation" (nicer, readability) but lack "race condition", "main thread" connection
        quotes=["It would be nicer to have the code organized this way to clean up the logic."]
    )
    result = validator.validate(candidate)
    
    assert not result.included, "Should reject when quote only supports motivation"
    assert result.failure_reason == "NoEvidence"

def test_quote_supports_constraint_downgrades_counterfactual(validator):
    """
    Test Case 2: Quote supports the constraint but does not support the specific counterfactual.
    Should result in inclusion but with downgraded counterfactual grade.
    """
    candidate = make_candidate(
        constraint="All network packets must be serialized with specific bitmask",
        counterfactual="Loose serialization causes desync in multiplayer",
        # Quote supports the constraint ("need strict serialization") 
        # but misses the specific consequence ("desync", "multiplayer")
        quotes=["We definitely need strict serialization bitmasks here to ensure data integrity."] 
    )
    result = validator.validate(candidate)
    
    assert result.included, "Should be included if constraint is supported"
    # Depending on strictness, this might be Weak or None. 
    # The requirement is "downgrade grade". If full support is "Strong", this should be "Weak".
    assert result.counterfactual_grade == "Weak", f"Expected Weak counterfactual grade, got {result.counterfactual_grade}"

def test_quote_refers_to_different_subsystem(validator):
    """
    Test Case 3: Quote refers to a different subsystem than the decision claims.
    (Simulated by disjoint keywords)
    """
    candidate = make_candidate(
        constraint="Audio engine must buffer 1024 samples",
        counterfactual="Unbuffered audio causes stuttering artifacts",
        # Quote talks about Physics and Jitter, not Audio or Stuttering
        quotes=["The physics engine needs more buffering to prevent jitter in object movement."]
    )
    result = validator.validate(candidate)
    
    assert not result.included, "Should reject when quote refers to different subsystem"
    assert result.failure_reason == "NoEvidence", f"Expected NoEvidence (keyword disjoint), got {result.failure_reason}"

def test_conflicting_quotes(validator):
    """
    Test Case 4: Conflicting quotes (one supports, one contradicts).
    """
    candidate = make_candidate(
        constraint="Must use UDP implementation for movement updates",
        counterfactual="TCP implementation causes unacceptable latency spikes",
        quotes=[
            "We must use UDP to avoid lag.",
            "I disagree, UDP is overkill and bad.", 
            "I don't think we need this."
        ]
    )
    result = validator.validate(candidate)
    
    # Validator should detect conflict markers
    assert not result.included, "Should reject conflicting quotes"
    assert result.failure_reason == "Ambiguous", f"Expected Ambiguous, got {result.failure_reason}"

def test_incoherent_constraint_counterfactual(validator):
    """
    Test Case 5: Constraint and counterfactual contradict each other or are too similar.
    (This maps to the existing 'Incoherent' check).
    """
    candidate = make_candidate(
        constraint="Must use immutable state objects",
        counterfactual="Must use immutable state objects", # Tautological/Circular
        quotes=["Immutable state prevents bugs."]
    )
    result = validator.validate(candidate)
    
    assert not result.included
    assert result.failure_reason == "Incoherent"

def test_trivial_quotes(validator):
    """
    Test Case 6: Trivial quotes (“LGTM”, “sounds good”) → reject NoEvidence
    """
    candidate = make_candidate(
        constraint="Must use integers for deterministic simulation",
        counterfactual="Floats cause desyncs across clients",
        quotes=["LGTM", "Sounds good", "Approved", "Nice work"]
    )
    result = validator.validate(candidate)
    
    assert not result.included, "Should reject trivial quotes"
    assert result.failure_reason == "NoEvidence"
