"""Pytest tests for the core module - offline, mocks subprocess."""

import json
import pytest
from unittest.mock import patch, MagicMock

from prompt_compare.core import run_variant, compare_variants


@patch("prompt_compare.core.subprocess.run")
def test_run_variant_ollama(mock_run):
    """run_variant should try Ollama first."""
    mock_run.return_value = MagicMock(returncode=0, stdout="Robot wrote code.")
    result = run_variant("Write a story about a robot.", endpoint=None, model="llama2")
    assert result == "Robot wrote code."
    # Verify ollama run was called
    call_kwargs = mock_run.call_args
    assert "ollama" in str(call_kwargs)


@patch("prompt_compare.core.subprocess.run")
def test_run_variant_openai_compatible(mock_run):
    """run_variant should fall back to OpenAI-compatible endpoint."""
    mock_run.return_value = MagicMock(
        returncode=0,
        stdout=json.dumps({"choices": [{"message": {"content": "OpenAI response"}}]}),
    )
    result = run_variant(
        "Write a story about a robot.",
        endpoint="http://localhost:8080",
        model="gpt-3.5-turbo",
    )
    assert result == "OpenAI response"


def test_compare_variants_returns_report():
    """compare_variants should return a report dict with expected keys."""
    with patch("prompt_compare.core.run_variant") as mock_run:
        mock_run.side_effect = [
            "Output 1",
            "Output 2",
        ]
        report = compare_variants(
            ["Prompt A", "Prompt B"],
            endpoint=None,
            model="gpt-3.5-turbo",
        )
        assert "variants" in report
        assert "scores" in report
        assert "summary" in report
        assert len(report["variants"]) == 2


def test_compare_variants_summary_format():
    """compare_variants summary should include per-prompt avg scores."""
    with patch("prompt_compare.core.run_variant") as mock_run:
        mock_run.side_effect = ["Output A", "Output B"]
        report = compare_variants(
            ["Prompt A", "Prompt B"],
            endpoint=None,
            model="gpt-3.5-turbo",
        )
        assert "Prompt 1: avg score" in report["summary"]
        assert "Prompt 2: avg score" in report["summary"]