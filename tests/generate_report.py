import json
import os
from darch.extraction.validator import DecisionValidator

def generate_report():
    # Load inputs and expectations
    base_path = os.path.dirname(__file__)
    fixtures_path = os.path.join(base_path, "fixtures", "decision_fixtures.json")
    expected_path = os.path.join(base_path, "fixtures", "decision_expected.json")
    output_path = os.path.join(base_path, "validation_report.md")
    
    with open(fixtures_path) as f:
        inputs = json.load(f)
    with open(expected_path) as f:
        expectations = json.load(f)
    
    expected_map = {item['id']: item for item in expectations}
    validator = DecisionValidator()
    
    report_lines = ["# Test Validation Report", "", "Detailed comparison of Inputs vs Validator Outputs.", ""]
    
    for candidate in inputs:
        case_id = candidate['id']
        expected = expected_map.get(case_id)
        if not expected:
            continue
            
        result = validator.validate(candidate)
        
        # Determine status
        status = "✅ PASS"
        
        # Logic mirroring the test
        if expected['expected_include']:
            if not result.included:
                status = f"❌ FAIL (Expected Include, Got Exclude: {result.failure_reason})"
            elif 'expected_type' in expected and result.type != expected['expected_type']:
                status = f"❌ FAIL (Type Mismatch: {result.type} != {expected['expected_type']})"
            elif 'expected_constraint_level' in expected and result.constraint_level != expected['expected_constraint_level']:
                status = f"❌ FAIL (Level Mismatch: {result.constraint_level} != {expected['expected_constraint_level']})"
        else:
            if result.included:
                status = "❌ FAIL (Expected Exclude, Got Include)"
            elif 'expected_failure_reason' in expected and result.failure_reason != expected['expected_failure_reason']:
                status = f"❌ FAIL (Reason Mismatch: {result.failure_reason} != {expected['expected_failure_reason']})"

        # Format Block
        report_lines.append(f"## {case_id}: {candidate['title']} {status}")
        report_lines.append(f"**Input:**")
        report_lines.append(f"- **Constraint:** `{candidate.get('proposed_constraint')}`")
        report_lines.append(f"- **Counterfactual:** `{candidate.get('proposed_counterfactual')}`")
        report_lines.append(f"- **Event:** `{candidate.get('event_type')}` | **Quotes:** {len(candidate.get('discussion_snippets', []))}")
        
        report_lines.append("")
        report_lines.append("**Expected:**")
        if expected['expected_include']:
            report_lines.append(f"- Included: Yes")
            report_lines.append(f"- Type: `{expected.get('expected_type')}`")
            report_lines.append(f"- Level: `{expected.get('expected_constraint_level')}`")
        else:
            report_lines.append(f"- Included: No")
            report_lines.append(f"- Reason: `{expected.get('expected_failure_reason')}`")
            
        report_lines.append("")
        report_lines.append("**Actual:**")
        if result.included:
            report_lines.append(f"- Included: Yes")
            report_lines.append(f"- Type: `{result.type}`")
            report_lines.append(f"- Level: `{result.constraint_level}`")
            report_lines.append(f"- Grade: `{result.counterfactual_grade}`")
        else:
            report_lines.append(f"- Included: No")
            report_lines.append(f"- Reason: `{result.failure_reason}`")
            
        report_lines.append("---")
        
    with open(output_path, "w") as f:
        f.write("\n".join(report_lines))
        
    print(f"Report generated at {output_path}")

if __name__ == "__main__":
    generate_report()
