import pytest
import os
from pathlib import Path

@pytest.fixture
def mock_pr_data():
    return {
        "number": 1234,
        "title": "Add custom shader language support",
        "state": "closed",
        "body": "Proposal to add custom shader language.",
        "comments": [
            {"author": "contributor", "body": "This would make shader development much easier"},
            {"author": "lead-maintainer", "body": "We cannot maintain a custom language alongside GLSL. Closing as wontfix."}
        ]
    }
