"""Core comparison logic for prompt variants."""

import subprocess
import sys
from pathlib import Path

from .rubric import score_rubric
from .report import format_markdown, to_json


def run_variant(prompt: str, endpoint: str, model: str = "gpt-3.5-turbo") -> str:
    """Run a single prompt variant against an OpenAI-compatible or Ollama endpoint.

    Tries ollama first, then falls back to a generic curl-based OpenAI-compatible call.
    """
    # Try Ollama
    try:
        result = subprocess.run(
            ["ollama", "run", model, prompt],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass

    # Try OpenAI-compatible via curl
    try:
        curl_cmd = [
            "curl",
            "-s",
            "-X",
            "POST",
            f"{endpoint}/v1/chat/completions",
            "-H",
            "Content-Type: application/json",
            "-d",
            json.dumps(
                {
                    "model": model,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.7,
                }
            ),
        ]
        result = subprocess.run(curl_cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            import json as _json
            data = _json.loads(result.stdout)
            return data.get("choices", [{}])[0].get("message", {}).get("content", "")
    except Exception:
        pass

    return f"[ERROR: Failed to get response from {endpoint}"]


def compare_variants(
    prompts: list[str],
    endpoint: str | None = None,
    model: str = "gpt-3.5-turbo",
    rubric: dict | None = None,
) -> dict:
    """Compare multiple prompt variants and return a report dict."""
    results = []
    for i, prompt in enumerate(prompts):
        output = run_variant(prompt, endpoint, model)
        scores = score_rubric(output, rubric)
        results.append({"prompt": prompt, "output": output, "scores": scores})

    # Build summary summary
    summary_parts = []
    for r in results:
        avg = sum(r["scores"].values()) / len(r["scores"]) if r["scores"] else 0
        summary_parts.append(f"Prompt {results.index(r) + 1}: avg score {avg:.1f}")
    summary = " | ".join(summary_parts)

    report = {
        "variants": results,
        "scores": {k: sum(r["scores"].get(k, 0) for r in results) for k in (rubric or DEFAULT_RUBRIC).keys()},
        "summary": summary,
    }
    return report