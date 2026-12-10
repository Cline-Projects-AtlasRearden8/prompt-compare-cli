"""Pytest tests for the report module - offline, no API keys required."""

import json

from prompt_compare.report import format_markdown, to_json


def test_format_markdown_returns_string():
    """format_markdown should return a string."""
    report = {
        "variants": [
            {"prompt": "Write a story about a robot.", "output": "Once upon a time..."},
            {"prompt": "Write a poem about a robot.", "output": "Silicon dreams..."},
        ],
        "scores": {"coherence": 4, "creativity": 3, "relevance": 5, "completeness": 4},
        "summary": "Both outputs were well-received.",
    }
    result = format_markdown(report)
    assert isinstance(result, str)
    assert "# Prompt Comparison Report" in result


def test_to_json_returns_string():
    """to_json should return a JSON string."""
    report = {"key": "value", "number": 42}
    result = to_json(report)
    assert isinstance(result, str)
    parsed = json.loads(result)
    assert parsed == report


def test_to_json_roundtrip():
    """to_json should produce valid JSON that roundtrips."""
    report = {"variants": [{"prompt": "test", "output": "out"}], "scores": {"coherence": 3}, "summary": "test"}
    result = to_json(report)
    parsed = json.loads(result)
    assert parsed == report