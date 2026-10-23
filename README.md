# Deterministic vs. Neural Transpilation (Python → C++)

Term project for CSCI680: AI for Software Engineering. See [design_doc.md](design_doc.md) for the study design.

## Layout

| Path | Contents |
| :--- | :--- |
| `configs/` | Experiment config (conditions, decoding, sandbox limits) and per-model configs |
| `prompts/` | Prompt templates (versioned; part of the method) |
| `docker/sandbox/` | Image that runs all untrusted code and the deterministic tools |
| `harness/` | C++ interface adapters and test templates, fixed before the main run |
| `src/transpile_study/` | Pipeline code; `study <stage>` CLI |
| `data/tasks/` | Curated task set and exclusion list (committed) |
| `runs/<run_id>/` | All outputs from one run; final runs committed, `pilot-*` / `debug-*` ignored |
| `results/` | Summary tables, figures, statistical output |
| `taxonomy/` | Failure codebook and manual coding sheets |
| `report/` | Final write-up |

## Setup (Linux)

```bash
uv sync
docker build -t transpile-study-sandbox:latest docker/sandbox
```

### Pilot (design doc §4.10)

Measures Qwen3-8B throughput on llama.cpp and projects the full experiment's GPU time. It starts and stops its own llama.cpp server (settings in `configs/pilot.yaml`, model path in `configs/models/qwen3-8b.yaml`):

```bash
uv run study fetch
uv run study pilot --run-id pilot-01           # llama bench, then every LLM call type x configuration on 60 tasks
uv run study pilot --run-id pilot-01 --report-only
```

Rerunning the same `--run-id` resumes an interrupted run. Output in `runs/pilot-01/`: `report.md`, `summary.json`, `calls.jsonl` (every prompt, raw response, token counts and timings), `bench.json`, `sample.json`, `manifest.json`.

### Main run

Start a llama.cpp server with the model from `configs/models/`, then run the stages in order:

```bash
uv run study fetch      # pinned sources from configs/datasets.yaml -> data/raw/
uv run study dataset
uv run study generate --run-id pilot-01 --model qwen2.5-coder-7b
uv run study annotate --run-id pilot-01
uv run study translate --run-id pilot-01 --model qwen2.5-coder-7b
uv run study transpile --run-id pilot-01
uv run study evaluate --run-id pilot-01
uv run study analyze --run-id pilot-01
```
