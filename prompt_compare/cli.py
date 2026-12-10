"""CLI entry point for prompt-compare-cli."""

import click

from .core import compare_variants


@click.group()
def main():
    """Prompt comparison CLI for side-by-side variant testing."""
    pass


@main.command("compare")
@click.option("--prompts", "-p", multiple=True, required=True, help="Prompt variant to test. Use multiple times for multiple variants.")
@click.option("--endpoint", default=None, help="OpenAI-compatible endpoint URL (e.g., http://localhost:11434 or http://api.openai.com/v1)")
@click.option("--model", default="gpt-3.5-turbo", help="Model name to use for generation.")
@click.option("--output", "-o", type=click.Path(), default=None, help="Save report to file (Markdown or JSON).")
def compare(prompts, endpoint, model, output):
    """Compare prompt variants side by side with rubric scoring."""
    click.echo(f"Comparing {len(prompts)} prompt variant(s)...")
    if endpoint:
        click.echo(f"Using endpoint: {endpoint}")
    else:
        click.echo("No endpoint configured; trying Ollama default.")

    rubric = {
        "coherence": {"desc": "How well the output flows logically and makes sense.", "scale": 5},
        "creativity": {"desc": "Originality and usefulness of the ideas presented.", "scale": 5},
        "relevance": {"desc": "How well the output addresses the prompt goal.", "scale": 5},
        "completeness": {"desc": "Whether the output covers all requested aspects.", "scale": 5},
    }

    report = compare_variants(list(prompts), endpoint, model, rubric)

    # Display results
    from .report import format_markdown
    click.echo(format_markdown(report))

    # Save to file if requested
    if output:
        report_json = report if output.endswith(".json") else None
        report_md = format_markdown(report) if output.endswith(".md") else None
        if not (report_json or report_md):
            click.echo("Unknown output format; use .md or .json extension.", err=True)
            return

        import json

        if output.endswith(".json"):
            with open(output, "w") as f:
                f.write(json.dumps(report, indent=2, ensure_ascii=False))
            click.echo(f"Report saved to {output}")
        elif output.endswith(".md"):
            with open(output, "w") as f:
                f.write(format_markdown(report))
            click.echo(f"Markdown report saved to {output}")


if __name__ == "__main__":
    main()