"""Scoring rubric for prompt variant comparison."""


DEFAULT_RUBRIC = {
    "coherence": {"desc": "How well the output flows logically and makes sense.", "scale": 5},
    "creativity": {"desc": "Originality and usefulness of the ideas presented.", "scale": 5},
    "relevance": {"desc": "How well the output addresses the prompt goal.", "scale": 5},
    "completeness": {"desc": "Whether the output covers all requested aspects.", "scale": 5},
}


def score_rubric(output_text: str, rubric: dict = None) -> dict:
    """Score an LLM output against the rubric.

    Note: This is a lightweight placeholder implementation.
    In a full system, this would use an LLM judge or heuristics.
    For now, returns mid-range scores to demonstrate the interface.
    """
    rubric = rubric or DEFAULT_RUBRIC
    results = {}
    for criterion, cfg in rubric.items():
        # Placeholder: return middle of range for demonstration
        results[criterion] = cfg["scale"] // 2
    return results