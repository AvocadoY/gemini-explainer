import json
import os
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.skipif(
    not os.getenv("GEMINI_API_KEY"),
    reason="GEMINI_API_KEY environment variable is required for system test.",
)
def test_explainer_end_to_end() -> None:
    """Run the CLI script on the demo presentation and verify JSON output creation."""
    demo_pptx = Path("test.pptx")
    expected_json = Path("test.json")

    assert demo_pptx.exists(), "Demo presentation 'test.pptx' must exist in the repo."

    # Clean up any pre-existing output file before running the test
    if expected_json.exists():
        expected_json.unlink()

    try:
        result = subprocess.run(
            [sys.executable, "main.py", str(demo_pptx)],
            capture_output=True,
            text=True,
            check=True,
        )
        assert expected_json.exists(), f"Output file '{expected_json}' was not created."

        with expected_json.open("r", encoding="utf-8") as file:
            data = json.load(file)

        assert isinstance(data, list), "Output JSON must be a list of slide entries."
        assert len(data) > 0, "Output JSON list should not be empty."

        for entry in data:
            assert "title" in entry
            assert "content" in entry
            assert "explanation" in entry
    finally:
        # Remove generated test artifact after verification
        if expected_json.exists():
            expected_json.unlink()