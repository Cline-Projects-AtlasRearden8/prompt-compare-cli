# prompt-compare-cli

Python CLI for prompt writers who test two prompt versions side by side by copying outputs into spreadsheets. Runs prompt variants against any OpenAI-compatible or Ollama endpoint, scores differences with a rubric, and saves reports in Markdown/JSON.

**Copyright (c) 2026 Asdale Dynamics, LLC**

## Usage

### Install

```bash
pip install .
```

### Run

Compare two prompt variants:

```bash
prompt-compare compare --prompts "Write a one-sentence story about a robot." "Write a one-sentence story about a dragon." --endpoint http://localhost:11434
```

Save results as Markdown:

```bash
prompt-compare compare --prompts "Write a one-sentence story about a robot." "Write a one-sentence story about a dragon." --endpoint http://localhost:11434 -o report.md
```

Save results as JSON:

```bash
prompt-compare compare --prompts "Write a one-sentence story about a robot." "Write a one-sentence story about a dragon." --endpoint http://localhost:11434 -o report.json
```

### Options

| Option | Short | Description |
|--------|-------|-------------|
| `--prompt` / `-p` | | Prompt variant to test. Use multiple times for multiple variants. |
| `--endpoint` | | OpenAI-compatible endpoint URL (e.g., `http://localhost:11434` for Ollama, or `https://api.openai.com/v1`). |
| `--model` | | Model name to use for generation. |
| `--output` / `-o` | | Save report to file (`.md` or `.json`). |