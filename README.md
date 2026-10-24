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
  tasks.py                        # Task, loaders, task selection, FewShotExample
  git.py                          # commit, clean-tree check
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

Settings in `configs/experiment.yaml`. Every command that needs the model starts and stops its own llama.cpp server.

What runs where (commands marked *planned* are not written yet):

| Command | When | What it does |
| :--- | :--- | :--- |
| `study fetch` | once | Downloads pinned sources into `data/raw/` |
| `study dataset` | once, and again at freeze to verify | Applies and records corrections, selects tasks, prepares few-shot examples (`data/tasks/`) |
| `study check-harness` | once | Stub-compiles every task's harness; validates HumanEval tasks with HumanEval-X |
| `study run --run-id X --run N` | per run (~15 h) | Executes the run's generation units in shuffled order, one step at a time (below) |
| `study evaluate --path P` | per run (~2 h), *planned* | Compiles and tests all five conditions, runs the Python tests on S1 output |
| `study start / stop / resume / status --run-id X` | wraps the above | run → evaluate for each run, then analyze, in the background (below) |
| `study analyze`, `study classify-failures`, `study detect` | after the runs, *planned* | Tables and bootstrap CIs; failure causes on harness-defect tasks; Python-draft detector |

Each generation unit runs its steps in order, and finishes before the next unit starts:

| Unit (one per …) | Steps in `study run` | Evaluated afterwards as |
| :--- | :--- | :--- |
| **C0** (task, config) | C0 call | C0 |
| **S1** (task, config) | S1 call → RightTyper → py2many → B call | S1_python, A, B |
| **B-oracle** (task, config) | reference RightTyper (first unit of the run that needs it) → B-oracle call | B_oracle |
| **A-oracle** (task) | reference RightTyper (first unit of the run that needs it) → py2many | A_oracle |

A truncated or unextractable S1 skips its RightTyper, py2many and B steps. The llama server starts only when a unit first needs an LLM call, so completing a run whose calls all exist uses no GPU.

```bash
uv run study run --run-id main --run 1                     # one main run; rerun the same command to resume
uv run study run --run-id debug-01 --run 1 --sample runs/pilot-01/sample.json --limit 4   # smoke test
uv run study run --run-id pilot-01 --sample runs/pilot-01/sample.json   # complete pilot-01 (flat layout, run 1)
```

- **Output:** `runs/<run-id>/run-<n>/{calls,annotations,transpiles}.jsonl` and `server.log`; `runs/<run-id>/manifest.json` holds the model's sha256 (hashed once) and one entry per run (git commit, config, llama.cpp version, sandbox image and tool versions, GPU snapshots). Without `--run`, the run writes pilot-01's flat layout, `runs/<run-id>/`.
- **Stopping:** Ctrl-C (or SIGTERM) finishes the step in flight, records it, and exits (the llama server and `docker` clients run in their own sessions, so the terminal's SIGINT reaches only `study`); a second Ctrl-C stops at once, and that step is redone on resume. Each step appends one record as it finishes, so a rerun continues every unit at its first missing step.
- **Clean tree:** a run refuses to start from uncommitted changes in what can change results (`src/`, `configs/`, `prompts/`, `docker/`, `harness/`, `data/tasks/` and `pyproject.toml`), unless its id starts with `pilot-` or `debug-`, or `--allow-dirty` is passed. The write-up (`README.md`, `report/`, `proposal/`) can be edited at any time.

### Starting, stopping and resuming

`study start` runs the whole pipeline in the background: for each run n, `study run` then `study evaluate`, then `study analyze` into `results/<run-id>/`. It survives closing the terminal.

```bash
uv run study start  --run-id main                     # runs 1 to the config's `runs` (3); --runs 1-3 or 1,3 to choose
uv run study start  --run-id debug-02 --runs 1 --sample runs/pilot-01/sample.json --limit 3   # smoke test
uv run study status --run-id main                     # process state, step, units and evals done per run, ETA
uv run study status                                   # one line per started run
uv run study stop   --run-id main                     # graceful: exits after the step in flight
uv run study stop   --run-id main --now               # kills it at once
uv run study resume --run-id main                     # relaunches the same command; finished work is skipped
```

- **Files:** `runs/<run-id>/control.json` records the command, pid, status (`starting`, `running`, `stopping`, `stopped`, `finished` or `failed`, with the error), current step, config sha256 and git commit. `runs/<run-id>/console.log` collects the pipeline's output (`tail -f` it).
- **`stop` versus `stop --now`:** `stop` sends SIGTERM. The step in flight finishes and is recorded, so nothing is lost, but the process may take up to about 3 minutes (one LLM call) to exit. `stop --now` kills the process group at once; the llama server dies with it, and every container labeled with the run id is killed. The step in flight is lost and redone on resume (one LLM call or one sandbox step). On a run that `died`, `stop --now` kills its leftover containers.
- **Start once, then resume:** a main run id is started once. `start` refuses an id that already has `control.json` or run records, so one run never mixes two commits; continue it with `resume`, or use a new run id (`pilot-` and `debug-` ids may start again). `start` and `resume` also refuse while another process (e.g. `study run`) holds the run's lock.
- **Resume:** every stage skips work its records already hold, so `resume` walks the steps again from the start. It refuses while the run is still running, and for a main run (an id not starting with `pilot-` or `debug-`) when `configs/experiment.yaml` differs from the one recorded at `start`, or a commit since then touches the frozen paths (the refusal names the files). Commits that touch only the write-up are fine.
- **Status:** a `running` run whose process has gone (a crash, a reboot) shows as `died`; `resume` continues it. Each run shows units done/total (tasks × configurations × 3 + tasks), evals done/total (tasks × configurations × 5 + tasks), duplicate records (expected 0), and its last activity. The ETA uses the rate over the last 50 completed units (or evaluations).
- **Freeze:** `start` refuses a main run from uncommitted changes in `src/`, `configs/`, `prompts/`, `docker/`, `harness/`, `data/tasks/` and `pyproject.toml`, and before every step the pipeline checks again: if the config, or anything in those paths, changed since `start` (committed or not), the run stops as `failed` before that step, naming what changed, and `resume` refuses it too. Leave them alone until the main run finishes. The write-up can be edited and committed while a main run goes on.
