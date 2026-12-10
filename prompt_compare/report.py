"""Report generation for prompt comparison results."""

import json
from datetime import datetime


def format_markdown(report: dict) -> str:
    """Format a comparison report as Markdown."""
    lines = []
    lines.append(f"# Prompt Comparison Report")
    lines.append(f"**Generated:** {datetime.utcnow().isoformat()}Z")
    lines.append("")
    lines.append(f"## Prompt Variants")
    for i, variant in enumerate(report["variants"]):
        lines.append(f"{i + 1}. **Prompt {i + 1}:** {variant['prompt'][:80]}{'...' if len(variant['prompt']) > 80 else ''}")
        lines.append(f"   Output: {variant['output'][:100]}{'...' if len(variant['output']) > 100 else ''}")
    lines.append("")
    lines.append(f"## Rubric Scores")
    for criterion, score in report["scores"].items():
        lines.append(f"- **{criterion}:** {score}")
    lines.append("")
    lines.append(f"## Summary")
    lines.append(report.get("summary", "No summary available."))
    return "\n".join(lines)


def to_json(report: dict) -> str:
    """Serialize a comparison report as JSON."""
    return json.dumps(report, indent=2, ensure_ascii=False)