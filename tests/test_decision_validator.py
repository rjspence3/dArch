import pytest
import json
import os
from darch.extraction.validator import DecisionValidator

def load_fixtures():
    # Load inputs and expectations from the fixtures directory
    base_path = os.path.dirname(__file__)
    fixtures_path = os.path.join(base_path, "fixtures", "decision_fixtures.json")
    expected_path = os.path.join(base_path, "fixtures", "decision_expected.json")
    
    with open(fixtures_path) as f:
        inputs = json.load(f)
    with open(expected_path) as f:
        expectations = json.load(f)
        
    return inputs, expectations

@pytest.mark.parametrize("candidate", load_fixtures()[0])
def test_decision_validator_case(candidate):
    _, expected_list = load_fixtures()
    expected_map = {item['id']: item for item in expected_list}
    
    case_id = candidate['id']
    expected = expected_map.get(case_id)
    
    if not expected:
        pytest.skip(f"No expectation found for {case_id}")
        
    validator = DecisionValidator()
    print(f"Testing Case {case_id}: {candidate['title']}")
    
    # Run validation
    result = validator.validate(candidate)
    
    # 1. Check Inclusion Logic
    if expected['expected_include']:
        assert result.included, \
            f"[{case_id}] Should be INCLUDED but was rejected. Reason: {result.failure_reason}"
        
        # 2. Check Classification (Type, Level, Grade)
        if 'expected_type' in expected:
             assert result.type == expected['expected_type'], \
                f"[{case_id}] Wrong Type. Got {result.type}, Expected {expected['expected_type']}"
        
        if 'expected_constraint_level' in expected:
            assert result.constraint_level == expected['expected_constraint_level'], \
                f"[{case_id}] Wrong Level. Got {result.constraint_level}, Expected {expected['expected_constraint_level']}"
        
        if 'expected_counterfactual_grade' in expected:
            assert result.counterfactual_grade == expected['expected_counterfactual_grade'], \
                f"[{case_id}] Wrong Grade. Got {result.counterfactual_grade}, Expected {expected['expected_counterfactual_grade']}"

        # 3. Check Evidence Quotes
        if 'must_contain_quote' in expected:
            found = any(expected['must_contain_quote'] in q for q in (result.evidence_quotes or []))
            assert found, \
                f"[{case_id}] Missing required evidence quote: '{expected['must_contain_quote']}'"

    else:
        # EXPECTED EXCLUSION
        assert not result.included, \
            f"[{case_id}] Should be EXCLUDED but was INCLUDED. (Failure Mode: {expected.get('note')})"
        
        # 4. Check Failure Reason
        if 'expected_failure_reason' in expected:
            assert result.failure_reason == expected['expected_failure_reason'], \
                f"[{case_id}] Wrong Failure Reason. Got {result.failure_reason}, Expected {expected['expected_failure_reason']}"

if __name__ == "__main__":
    test_decision_validator_logic()
