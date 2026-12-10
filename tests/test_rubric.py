"""Pytest tests for the rubric module - offline, no API keys required."""

from prompt_compare.rubric import score_rubric, DEFAULT_RUBRIC


def test_default_rubric_has_four_criteria():
    """DEFAULT_RUBRIC should contain coherence, creativity, relevance, completeness."""
    assert set(DEFAULT_RUBRIC.keys()) == {"coherence", "creativity", "relevance", "completeness"}


def test_score_rubric_returns_dict():
    """score_rubric should return a dict with all criteria keys."""
    result = score_rubric("test output")
    assert isinstance(result, dict)
    assert set(result.keys()) == {"coherence", "creativity", "relevance", "completeness"}


def test_score_rubric_values_are_integers():
    """Score values should be integers."""
    result = score_rubric("test output")
    for v in result.values():
        assert isinstance(v, int)


def test_score_rubric_values_in_range():
    """Score values should be within the rubric scale (1-5)."""
    result = score_rubric("test output")
    for criterion, cfg in DEFAULT_RUBRIC.items():
        assert 1 <= result[criterion] <= cfg["scale"], f"{criterion} score {result[criterion]} out of scale"