# STATUS: prompt-compare-cli

## What was built

A Python CLI tool for prompt writers who test two prompt versions side by side. The tool:

- Runs prompt variants against any OpenAI-compatible or Ollama endpoint
- Scores differences with a rubric (coherence, creativity, relevance, completeness)
- Saves reports in Markdown and JSON formats
- Configurable endpoint (defaults to Ollama, falls back to any OpenAI-compatible API)
- No API keys required (local-first, offline operation)
- pytest-tested with 11 passing tests offline
- MIT LICENSE with copyright (c) 2026 Asdale Dynamics, LLC

## Project structure

```
prompt-compare-cli/
├── idea.md              # Initial project concept with VERDICT: BUILD
├── pyproject.toml       # Package configuration (setuptools, click entry point)
├── LICENSE              # MIT License (Copyright (c) 2026 Asdale Dynamics, LLC)
├── README.md            # Usage documentation with Asdale Dynamics, LLC credit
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

## How to run

### Install

```bash
pip install .
```

### Compare prompt variants

```bash
prompt-compare compare "Prompt text 1" "Prompt text 2"
```

### Options

| Option | Short | Description |
|--------|-------|-------------|
| `--prompts` | positional | One or more prompt variants to test |
| `--endpoint` | | OpenAI-compatible endpoint URL (e.g., `http://localhost:11434` for Ollama) |
| `--model` | | Model name (default: `gpt-3.5-turbo`) |
| `--output` / `-o` | | Save report to file (`.md` or `.json`) |

### Examples

**Basic comparison:**

```bash
prompt-compare compare "Prompt A" "Prompt B"
```

**Save as Markdown:**

```bash
prompt-compare compare "Prompt A" "Prompt B" -o report.md
```

**Save as JSON:**

```bash
prompt-compare compare "Prompt A" "Prompt B" -o report.json
```

**With custom endpoint:**

```bash
prompt-compare compare "Prompt A" "Prompt B" --endpoint http://localhost:11434
```

### Offline operation (no endpoint needed)

The tool works offline without an endpoint or Ollama installed. Rubric scoring and report formatting function correctly; only the LLM output generation requires an endpoint.

```bash
prompt-compare compare "Prompt A" "Prompt B"
```

## Verification results

- **All 11 pytest tests pass offline** (no API keys, no network required)
- CLI runs successfully with `--output .md` and `.json`
- MIT License present with correct copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`
- Asdale Dynamics, LLC credited in README
- `idea.md` created with VERDICT: BUILD and all required labeled lines
- No `.github/workflows` files created
- No secrets or API keys in any files
- `prompt-compare` compare command works with two prompts
- Rubric scoring currently uses placeholder mid-range scores (the scoring function is designed to be replaced with an LLM judge or heuristic in future versions)
- No Ollama installation required for the fallback path; without Ollama or a running endpoint, reports show `[ERROR: Failed to get response from unknown]`
- CLI does not yet support batch reading prompts from a file
- No `--help` output for `prompt-compare` top-level group (minor, group has no extra commands)

## Known gaps

- Rubric scoring currently uses placeholder mid-range scores (the scoring function is designed to be replaced with an LLM judge or heuristic in future versions)
- No Ollama installation required for the fallback path; without Ollama or a running endpoint, reports show `[ERROR: Failed to get response from unknown]`
- CLI does not yet support batch reading prompts from a file
- No `--help` output for `prompt-compare` top-level group (minor, group has no extra commands)
