import pytest
import json

# Pseudocode / Template for Test Implementation

def load_fixtures():
    with open('tests/fixtures/decision_fixtures.json') as f:
        inputs = json.load(f)
    with open('tests/fixtures/decision_expected.json') as f:
        expected = json.load(f)
    return inputs, expected

def test_decision_extractor_logic():
    inputs, expected_map = load_fixtures()
    expected_dict = {item['id']: item for item in expected_map}

    for candidate in inputs:
        case_id = candidate['id']
        expected = expected_dict[case_id]
        
        # Simulated "Run Extractor" - in real test, this calls your class
        # result = extractor.process(candidate)
        
        # 1. Check Inclusion Logic
        if expected['expected_include']:
            assert result.included, \
                f"[{case_id}] Should be included but was rejected. Reason: {result.rejection_reason}"
            
            # 2. Check Classification
            assert result.type == expected['expected_type']
            assert result.constraint_level == expected['expected_constraint_level']
            assert result.counterfactual_grade == expected['expected_counterfactual_grade']
            
            # 3. Check Evidence
            if 'must_contain_quote' in expected:
                found_quote = any(expected['must_contain_quote'] in q for q in result.evidence_quotes)
                assert found_quote, f"[{case_id}] Missing evidence quote: {expected['must_contain_quote']}"

            # 4. Collateral Check (Hard Rule)
            # Ensure strong counterfactuals mention specific keywords
            COLLATERAL_KEYWORDS = ['determinism', 'compatibility', 'serialization', 'sync', 'protocol']
            if result.counterfactual_grade == 'Strong':
                has_collateral = any(k in result.counterfactual.lower() for k in COLLATERAL_KEYWORDS)
                assert has_collateral, f"[{case_id}] Strong counterfactual must mention collateral damage."

        else:
            assert not result.included, \
                f"[{case_id}] Should be excluded but was included."
            
            # 5. Check Failure Reason
            if 'expected_failure_reason' in expected:
                assert result.failure_reason == expected['expected_failure_reason'], \
                    f"[{case_id}] Excluded for wrong reason. Got {result.failure_reason}, expected {expected['expected_failure_reason']}"

