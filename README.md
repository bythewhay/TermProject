# Deterministic vs. Neural Transpilation (Python → C++)

Term project for CSCI680: AI for Software Engineering. See [design_doc.md](design_doc.md) for the study design.

## Layout

| Path | Contents |
| :--- | :--- |
| `configs/` | Experiment config (conditions, decoding, sandbox limits) and per-model configs |
| `prompts/` | Prompt templates (versioned; part of the method) |
| `docker/sandbox/` | Image that runs all untrusted code and the deterministic tools |
| `harness/` | C++ interface adapters and test templates, fixed before the main run |
| `src/transpile_study/` | Pipeline code; `study <stage>` CLI. Each stage folder holds its command entry modules plus a `components/` folder for code only that stage uses; code used by two or more stages lives in `shared/`. Layout below |
| `data/tasks/` | Curated task set and exclusion list (committed) |
| `runs/<run_id>/` | All outputs from one run; final runs committed, `pilot-*` / `debug-*` ignored |
| `results/` | Summary tables, figures, statistical output |
| `taxonomy/` | Failure codebook and manual coding sheets |
| `report/` | Final write-up |

Code layout (`src/transpile_study/`):

```
cli.py
shared/                           # used by two or more stages
  config.py                       # load_config
  tasks.py                        # Task, loaders, FewShotExample
  extract.py  prompts.py  normalize.py
  inference/{client,server}.py
  sandbox/{runner,driver}.py      # Docker runner + in-container driver
  records.py  control.py  parallel.py    # JSONL logs + RunState; stop flag + locks; worker pool
  cpp.py                          # harness, assembly, compile + run, classification
  python_tests.py                 # Python test runs
  righttyper.py                   # prepare_input
  adapter.py                      # signature parsing, wrapper, adapted assembly
  units.py                        # generation units and their steps
  caps.py                         # simulate_cap
dataset/                          # study fetch | dataset | check-harness
  fetch.py  select.py  harness_check.py
  components/{corrections,selection,few_shot}.py
pilot/                            # study pilot
  run.py
  components/{bench,projection,report}.py
run/                              # study run
  orchestrate.py
  components/{py2many,messages}.py
evaluate/                         # study evaluate
  stage.py
  components/inputs.py
analysis/                         # study analyze | classify-failures
  report.py  classify.py
  components/{attempts,metrics,bootstrap,failure_causes}.py
control/                          # study start | stop | resume | status
  commands.py  components/{state,process,pipeline,progress}.py
detect/                           # study detect | detector-sample | detector-eval
  stage.py  labels.py  components/{regions,classify,drafts}.py
harness/adapters/convert.hpp      # C++ conversion rules
```

Some of these modules are planned and not yet written.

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
