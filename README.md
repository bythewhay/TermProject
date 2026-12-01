# Deterministic vs. Neural Transpilation (Python → C++)

Term project for CSCI680: AI for Software Engineering. See [design_doc.md](design_doc.md) for the study design and [report/writeup/main.pdf](report/writeup/main.pdf) for the report. **To check or replicate the results, start with [REPLICATION.md](REPLICATION.md).** This README is the operator's manual for every command.

## Layout

| Path | Contents |
| :--- | :--- |
| `configs/` | Experiment config (configurations, sampling, runs, sandbox limits, llama.cpp pin) and the model config (`models/qwen3-8b.yaml`, with its pinned file hash) |
| `prompts/` | Prompt templates (versioned; part of the method) |
| `docker/sandbox/` | Image that runs all untrusted code and the deterministic tools |
| `harness/` | C++ conversion rules for the py2many adapter (`adapters/convert.hpp`), fixed before the main run |
| `corrections/` | The corrected solution sets, beside the published ones and never overwriting them: 14 reference edits (`references_corrected.yaml`) and 9 HumanEval-X solutions (`humaneval_x_corrected.yaml`), each with a note |
| `src/transpile_study/` | Pipeline code; `study <stage>` CLI. Each stage folder holds its command entry modules plus a `components/` folder for code only that stage uses; code used by two or more stages lives in `shared/`. Layout below |
| `data/tasks/` | Curated task set, few-shot examples, exclusions, corrections, reference check and harness check (committed) |
| `runs/<run_id>/` | All outputs from one run; final runs committed, `pilot-*` / `debug-*` ignored |
| `results/` | Summary tables, figures, statistical output |
| `taxonomy/` | Hand labels for checking the Python-draft detector (`detector/`); `codebook.md` is obsolete (design doc §14) |
| `report/` | Final write-up and running notes (`notes.md`) |
| `proposal/` | Course proposal |
| `docs/superpowers/plans/` | Implementation plans and their open follow-ups |
| `tests/` | Test suite; tests marked `sandbox` need Docker and the sandbox image |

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
  records.py  control.py  parallel.py    # JSONL logs, RunState, eval keys; stop flag + locks; worker pool
  spawn.py                        # child processes in their own session
  cpp.py                          # harness, assembly, compile + run, classification
  python_tests.py                 # Python test runs
  righttyper.py                   # prepare_input
  adapter.py                      # signature parsing, wrapper, adapted assembly
  units.py                        # generation units and their steps
  caps.py                         # simulate_cap
dataset/                          # study fetch | dataset | check-harness
  fetch.py  select.py  harness_check.py
  components/{corrections,corrected_sets,humaneval_x,selection,few_shot}.py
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
  components/{attempts,metrics,bootstrap,tables,record_tables,failure_causes,python_drafts}.py
control/                          # study start | stop | resume | status
  commands.py  components/{state,process,pipeline,progress}.py
detect/                           # study detect | detector-sample | detector-label | detector-eval
  stage.py  labels.py  labeler.py  components/{regions,classify,drafts}.py  components/labeler.html
harness/adapters/convert.hpp      # C++ conversion rules
corrections/*_corrected.yaml      # corrected references and HumanEval-X solutions, with notes
```

## Setup (Linux)

```bash
python3 -m venv .venv
.venv/bin/pip install -e . --group dev
docker build -t transpile-study-sandbox:latest docker/sandbox
.venv/bin/pytest -q                  # tests marked `sandbox` skip when Docker or the image is unavailable
```

### Pilot (design doc §4.10)

Measures Qwen3-8B throughput on llama.cpp and projects the full experiment's GPU time. It starts and stops its own llama.cpp server (settings in `configs/pilot.yaml`, model path in `configs/models/qwen3-8b.yaml`):

```bash
.venv/bin/study fetch
.venv/bin/study pilot --run-id pilot-01           # llama bench, then every LLM call type x configuration on 60 tasks
.venv/bin/study pilot --run-id pilot-01 --report-only
```

Rerunning the same `--run-id` resumes an interrupted run. Output in `runs/pilot-01/`: `report.md`, `summary.json`, `calls.jsonl` (every prompt, raw response, token counts and timings), `bench.json`, `sample.json`, `manifest.json`.

### Main run

Settings in `configs/experiment.yaml`. Every command that needs the model starts and stops its own llama.cpp server.

What runs where:

| Command | When | What it does |
| :--- | :--- | :--- |
| `study fetch` | once | Downloads pinned sources into `data/raw/` |
| `study dataset` | once, and again at freeze to verify | Applies and records corrections, selects tasks, checks each published and corrected reference against its tests (recorded, not excluded), prepares the HumanEval-X few-shot examples (`data/tasks/`) |
| `study check-harness` | once | Stub-compiles every task's harness, looks for contradictory asserts, validates HumanEval tasks with HumanEval-X's published and corrected solutions |
| `study run --run-id X --run N` | per run (~16 h) | Executes the run's generation units in shuffled order, one step at a time (below) |
| `study evaluate --path P` | per run (~2 h) | Compiles and tests all five conditions, runs the Python tests on S1 output (below) |
| `study start / stop / resume / status --run-id X` | wraps the above | run → evaluate for each run, then analyze, in the background (below) |
| `study analyze`, `study classify-failures` | after the runs | Tables and bootstrap CIs; failure causes on the harness-defect tasks (below) |
| `study detect`, `study detector-sample`, `study detector-label`, `study detector-eval` | after the runs | Python-draft detector and its hand-labeled check (below) |

Each generation unit runs its steps in order, and finishes before the next unit starts:

| Unit (one per …) | Steps in `study run` | Evaluated afterwards as |
| :--- | :--- | :--- |
| **C0** (task, config) | C0 call | C0 |
| **S1** (task, config) | S1 call → RightTyper → py2many → B call | S1_python, A, B |
| **B-oracle** (task, config) | reference RightTyper (first unit of the run that needs it) → B-oracle call | B_oracle |
| **A-oracle** (task) | reference RightTyper (first unit of the run that needs it) → py2many | A_oracle |

A truncated or unextractable S1 skips its RightTyper, py2many and B steps. The llama server starts only when a unit first needs an LLM call, so completing a run whose calls all exist uses no GPU.

```bash
.venv/bin/study run --run-id main --run 1                     # one main run; rerun the same command to resume
.venv/bin/study run --run-id debug-01 --run 1 --sample runs/pilot-01/sample.json --limit 4   # smoke test
.venv/bin/study run --run-id pilot-01 --sample runs/pilot-01/sample.json   # complete pilot-01 (flat layout, run 1)
```

- **Output:** `runs/<run-id>/run-<n>/{calls,annotations,transpiles}.jsonl` and `server.log`; `runs/<run-id>/manifest.json` holds the model's sha256 and one entry per run (git commit, config, llama.cpp version, sandbox image and tool versions, GPU snapshots), with one line per session (start or resume: its git commit, sandbox image id, llama.cpp version and model sha256). Every session hashes the model and refuses to start when the file or `llama version` differs from its pin (`sha256` in `configs/models/qwen3-8b.yaml`, `llama_version` in `configs/experiment.yaml`). Without `--run`, the run writes pilot-01's flat layout, `runs/<run-id>/`.
- **Stopping:** Ctrl-C (or SIGTERM) finishes the step in flight, records it, and exits (the llama server and `docker` clients run in their own sessions, so the terminal's SIGINT reaches only `study`); a second Ctrl-C stops at once, and that step is redone on resume. Each step appends one record as it finishes, so a rerun continues every unit at its first missing step.
- **Sandbox errors:** a RightTyper or py2many step whose container fails to start (a transient Docker error) is tried three times, a few seconds apart; if it still fails, the run stops with the error and that step is redone on resume.
- **Clean tree:** a run refuses to start from uncommitted changes in what can change results (`src/`, `configs/`, `prompts/`, `docker/`, `harness/`, `corrections/`, `data/tasks/` and `pyproject.toml`), unless its id starts with `pilot-` or `debug-`, or `--allow-dirty` is passed. The write-up (`README.md`, `report/`, `proposal/`) can be edited at any time.

### Evaluating

```bash
.venv/bin/study evaluate --path runs/main/run-1          # compile and test every program not evaluated yet
.venv/bin/study evaluate --path runs/main/run-1 --redo   # archive evals.jsonl as evals.<timestamp>.jsonl, evaluate all again
.venv/bin/study evaluate --path runs/main/run-1 --redo-harness-errors   # evaluate again only keys that failed on a known harness error
.venv/bin/study header-check --path runs/main/run-1 --workers 10        # sensitivity check: failed compiles again with <bits/stdc++.h> first
```

One record per (task, condition, configuration, run) goes to `runs/<run-id>/run-<n>/evals.jsonl`; a failure is assigned to the first step it reaches (truncation, extraction, transpiler rejection, compile error, sanitizer error, timeout, failed test). Programs run one at a time by default, so compile times are uncontended. A sandbox error is retried three times; an evaluation that still fails, or fails with any other error, stays unrecorded, and the command then exits non-zero (`evaluate incomplete`). Rerun it to retry those. The analysis keeps the first compile and test times through a `--redo`.

`--redo-harness-errors` appends new records (`redo: true`) for the keys whose latest record failed on a known harness error (`records.HARNESS_ERRORS`: the missing cppitertools headers, or g++ killed by the file-size limit), and archives nothing. Such a record never supplies a key's times. `header-check` writes `header_check.jsonl` and leaves `evals.jsonl` untouched; `study analyze --header-fix` lays it over the evaluations (`report/notes.md`, "Header-fix sensitivity check").

### Analysis

```bash
.venv/bin/study analyze --path runs/main/run-1 --path runs/main/run-2 --path runs/main/run-3 --out results/main
.venv/bin/study analyze --path runs/pilot-01 --sample runs/pilot-01/sample.json --out results/pilot-01
.venv/bin/study classify-failures --path runs/main/run-1 --path runs/main/run-2 --path runs/main/run-3 --out results/main
```

- **`analyze`** writes `summary.md` and one CSV per table: performance, tokens and time by stage, tasks never solved, stage-1 pass rate and outcome breakdown, silent repair, support and annotation rates, the adapter diagnostic, the RQ1–RQ3 paired-bootstrap comparisons, A-oracle determinism and simulated lower caps; and, once `study detect` has run, the Python-draft tables. `completeness.csv` counts, per run directory, the generation units not done and the evaluations still pending; when any are missing, `summary.md` opens with an **INCOMPLETE** block. `--sample` (and `--limit`) say which tasks the runs were meant to cover, as given to `study run`; by default every task in `data/tasks/tasks.jsonl`.
- **`classify-failures`** writes `untestable.md` and `untestable.csv`: why attempts fail on the harness-defect tasks (from `data/tasks/harness_validation.csv`), and the headline metrics with and without those tasks.

### Python-draft detector

```bash
.venv/bin/study detect --path runs/main/run-1      # detections.jsonl; rerun to resume
.venv/bin/study detector-sample --path runs/pilot-01 --path runs/pilot-02/run-2 --n 50 --positive-share 0.5 \
    --out taxonomy/detector/dev                    # traces/, prompts/ and an empty labels.csv to fill in by hand
.venv/bin/study detector-label --dir taxonomy/detector/dev   # a local page for filling labels.csv; Ctrl-C stops it
.venv/bin/study detector-eval --labels taxonomy/detector/dev/labels.csv --path runs/pilot-01 --path runs/pilot-02/run-2
```

- **`detect`** looks for Python drafts in the reasoning of a run's thinking-mode C0, B and B-oracle calls. It counts draft tokens with a CPU-only llama server (no GPU layers) on the configured port + 1, so it needs no GPU. Each record also lists the trace's Python regions by category (`quotation`, `edited_copy`, `new_draft`) and counts Python fragments in prose (`inline_referenced`, `inline_new`, `inline_ambiguous`). `analyze` reports these in `python_draft_categories.csv`.
- **`detector-sample`** samples traces for hand labeling, over-sampling detector positives (`--positive-share`), without writing the detector's verdict. Fill `has_draft` in `labels.csv` with `yes` or `no`; blank rows are skipped, and any other value is an error. It refuses to overwrite a `labels.csv` that already holds hand labels.
- **`detector-label`** serves a page on `http://127.0.0.1:8093/` for labeling one trace at a time, with the reasoning beside the full prompt the model received. It saves to `labels.csv` as you go, works from the keyboard, and never reads the detector's output. It takes little CPU, so it is fine during a main run.
- **`detector-eval`** prints the detector's precision and recall against the filled labels.

### Starting, stopping and resuming

`study start` runs the whole pipeline in the background: for each run n, `study run` then `study evaluate`, then `study analyze` into `results/<run-id>/`. It survives closing the terminal.

```bash
.venv/bin/study start  --run-id main                     # runs 1 to the config's `runs` (3); --runs 1-3 or 1,3 to choose
.venv/bin/study start  --run-id debug-02 --runs 1 --sample runs/pilot-01/sample.json --limit 3   # smoke test
.venv/bin/study status --run-id main                     # process state, step, units and evals done per run, ETA
.venv/bin/study status                                   # one line per started run
.venv/bin/study stop   --run-id main                     # graceful: exits after the step in flight
.venv/bin/study stop   --run-id main --now               # kills it at once
.venv/bin/study resume --run-id main                     # relaunches the same command; finished work is skipped
```

- **Files:** `runs/<run-id>/control.json` records the command, pid, status (`starting`, `running`, `stopping`, `stopped`, `finished` or `failed`, with the error), current step, config sha256 and git commit. `runs/<run-id>/console.log` collects the pipeline's output (`tail -f` it).
- **`stop` versus `stop --now`:** `stop` sends SIGTERM. The step in flight finishes and is recorded, so nothing is lost, but the process may take up to about 3 minutes (one LLM call) to exit. `stop --now` kills the process group at once; the llama server dies with it, and every container labeled with the run id is killed. The step in flight is lost and redone on resume (one LLM call or one sandbox step). On a run that `died`, `stop --now` kills its leftover containers.
- **Start once, then resume:** a main run id is started once. `start` refuses an id that already has `control.json` or run records, so one run never mixes two commits; continue it with `resume`, or use a new run id (`pilot-` and `debug-` ids may start again). `start` and `resume` also refuse while another process (e.g. `study run`) holds the run's lock.
- **Incomplete evaluation:** when an `evaluate-<n>` step leaves evaluations unrecorded (sandbox errors that outlived their retries), the run stops as `failed` ("N evaluations failed; resume to retry") before `analyze`, so the analysis never runs on missing records; `resume` retries them.
- **Resume:** every stage skips work its records already hold, so `resume` walks the steps again from the start. It refuses while the run is still running, and for a main run (an id not starting with `pilot-` or `debug-`) when `configs/experiment.yaml` differs from the one recorded at `start`, a commit since then touches the frozen paths (the refusal names the files), or the sandbox image, llama.cpp version or model hash differs from the run's first session (below). Commits that touch only the write-up are fine.
- **Status:** a `running` run whose process has gone (a crash, a reboot) shows as `died`, also when the kernel has since given its pid to an unrelated process (the pid must still be `study start --run-id <id>`); `resume` continues it. Each run shows units done/total (tasks × configurations × 3 + tasks), evals done/total (tasks × configurations × 5 + tasks), duplicate records (expected 0; after `evaluate --redo-harness-errors` or `header-check --redo-harness-errors`, which append, one per redone key), and its last activity. The ETA uses the rate over the last 50 completed units (or evaluations).
- **Freeze:** `start` refuses a main run from uncommitted changes in `src/`, `configs/`, `prompts/`, `docker/`, `harness/`, `corrections/`, `data/tasks/` and `pyproject.toml`, and before every step the pipeline checks again: if the config, or anything in those paths, changed since `start` (committed or not), or the sandbox image id, `llama version` or model hash differs from the run's first recorded session, the run stops as `failed` before that step, naming what changed, and `resume` refuses it too. When Docker cannot describe the image, the check fails with that error rather than being skipped. Leave them alone until the main run finishes. The write-up can be edited and committed while a main run goes on.
