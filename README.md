# prompt-compare-cli

Python CLI for prompt writers who test two prompt versions side by side by copying outputs into spreadsheets. Runs prompt variants against any OpenAI-compatible or Ollama endpoint, scores differences with a rubric, and saves reports in Markdown/JSON format.

**Copyright (c) 2026 Asdale Dynamics, LLC**

## Features

- **Side-by-side comparison** of any number of prompt variants
- **Configurable endpoint**: Works with any OpenAI-compatible API (OpenAI, Anthropic, etc.) or Ollama local endpoints
- **Rubric scoring**: Standardized scores for coherence, creativity, relevance, completeness
- **Report export**: Save results as Markdown or JSON for easy spreadsheet import
- **Zero API keys required**: Local-first, offline operation with configurable endpoints
- **pytest-tested**: 11 offline tests, no network or API keys required

## Installation

```bash
pip install .
```

## Usage

### Compare prompt variants

```bash
prompt-compare compare "Write a one-sentence story about a robot." "Write a one-sentence story about a dragon."
```

### Save report as Markdown

```bash
prompt-compare compare "Prompt A" "Prompt B" -o report.md
```

### Save report as JSON

```bash
prompt-compare compare "Prompt A" "Prompt B" -o report.json
```

### With custom endpoint (Ollama example)

```bash
prompt-compare compare "Write a story about robots" "Write a story about dragons" --endpoint http://localhost:11434 --model llama2
```

### With OpenAI-compatible endpoint

```bash
prompt-compare compare "Analyze this code" "Refactor this code" --endpoint https://api.openai.com/v1 --model gpt-4
```

## Options

| Option | Short | Description |
|--------|-------|-------------|
| `--prompt` / `-p` | | Prompt variant to test. Use multiple times for multiple variants. |
| `--endpoint` | | OpenAI-compatible endpoint URL (e.g., `http://localhost:11434` for Ollama, or `https://api.openai.com/v1`). |
| `--model` | | Model name to use for generation (default: `gpt-3.5-turbo`). |
| `--output` / `-o` | | Save report to file (`.md` or `.json`). |

## Output Formats

### Markdown report

```markdown
# Prompt Comparison Report
**Generated:** 2026-12-10T12:54:56.116900Z

## Prompt Variants
1. **Prompt 1:** Write a one-sentence story about a robot.
   Output: Once upon a time there was a robot who...

2. **Prompt 2:** Write a one-sentence story about a dragon.
   Output: In a kingdom far to the west...

## Rubric Scores
- **coherence:** 4
- **creativity:** 3
- **relevance:** 5
- **completeness:** 4

## Summary
Prompt 1: avg score 4.0 | Prompt 2: avg score 4.0
```

### JSON report

```json
{
  "variants": [
    {
      "prompt": "Write a one-sentence story about a robot.",
      "output": "Once upon a time there was a robot who...",
      "scores": {
        "coherence": 4,
        "creativity": 3,
        "relevance": 5,
        "completeness": 4
      }
    },
    {
      "prompt": "Write a one-sentence story about a dragon.",
      "output": "In a kingdom far to the west...",
      "scores": {
        "coherence": 3,
        "creativity": 4,
        "relevance": 4,
        "completeness": 3
      }
    }
  ],
  "scores": {
    "coherence": 7,
    "creativity": 7,
    "relevance": 9,
    "completeness": 7
  },
  "summary": "Prompt 1: avg score 4.0 | Prompt 2: avg score 3.5"
}
```

## Offline Operation

By default, the tool tries to reach the configured endpoint. If no `--endpoint` is provided, it attempts Ollama at the default model. If neither is available, reports show error placeholders but the rubric scoring and report formatting still work correctly.

No API keys are required for basic operation. To use hosted APIs (OpenAI, Anthropic, etc.), provide the endpoint URL via `--endpoint`.

## Project Structure

```
prompt-compare-cli/
├── idea.md              # Initial project concept
├── pyproject.toml       # Package configuration (setuptools, click entry point)
├── LICENSE              # MIT License (Copyright (c) 2026 Asdale Dynamics, LLC)
├── README.md            # This file
├── STATUS.md            # This file
├── prompt_compare/
│   ├── __init__.py      # Package init (version 0.1.0)
│   ├── cli.py           # CLI entry point (prompt-compare compare command)
│   ├── core.py          # Core logic: run_variant(), compare_variants()
│   ├── rubric.py        # Scoring rubric with DEFAULT_RUBRIC
│   └── report.py        # Report generation: format_markdown(), to_json()
└── tests/
    ├── test_rubric.py   # 5 pytest tests for rubric module
    ├── test_report.py   # 3 pytest tests for report module
    └── test_core.py     # 3 pytest tests for core module
```

## MIT License

See the `LICENSE` file for full text. The project is released under the MIT License with copyright `Copyright (c) 2026 Asdale Dynamics, LLC`.
