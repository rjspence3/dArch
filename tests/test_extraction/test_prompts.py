from darch.extraction.prompts import build_extraction_prompt

def test_extraction_prompt_format(mock_pr_data):
    """Test that prompt includes all necessary fields."""
    prompt = build_extraction_prompt(
        pr_title=mock_pr_data["title"],
        pr_body=mock_pr_data["body"],
        state=mock_pr_data["state"],
        comments=mock_pr_data["comments"]
    )
    
    assert mock_pr_data["title"] in prompt
    assert "lead-maintainer" in prompt
    assert "This would make shader development much easier" in prompt
    assert "OUTPUT JSON" in prompt
