# Replicating "The Python Detour"

This guide is for a reader who wants to check the study's results: a reviewer, an instructor or a student. It starts with what you can check by reading, then reproduces the results in three levels of effort, each needing more hardware than the last. The report is [`report/writeup/main.pdf`](report/writeup/main.pdf). The operator's manual for every command is the [README](README.md), and the design, written before the main run, is [`design_doc.md`](design_doc.md).

## The study in brief

How much do tokens and time cost when an LLM reaches C++ through Python instead of writing C++ directly? Qwen3-8B (Q4_K_M, llama.cpp, one RTX 3080 10 GB) solves 512 MultiPL-E C++ tasks (152 HumanEval, 360 MBPP), three runs each.

* **Conditions.** C0 writes C++ directly. A has the model write Python (stage 1), which py2many translates. B has the model write Python and then translate it itself. A-oracle and B-oracle are the same two translations starting from the reference Python.
* **Configurations.** Baseline (zero-shot, thinking off), few-shot (three held-out examples) and thinking (zero-shot, thinking on). Every call in a pipeline uses the same configuration.
* **Measures.** pass@1, tokens per correct solution and seconds per correct solution, with paired bootstrap 95% CIs (2,000 draws, seed 680, tasks resampled with their runs).
* **Research questions.** RQ1: is writing Python cheaper than writing C++? RQ2: does the detour reach correct C++ more cheaply? RQ3: is thinking or few-shot the cheaper way to spend tokens?

## Level 0: read the results (no setup)

| What | Where |
| :--- | :--- |
| The report | `report/writeup/main.pdf` (source `main.tex`) |
| Every table, as scored | `results/main/summary.md`, with one CSV per table beside it |
| Header-adjusted sensitivity check | `results/header-fix/summary.md` (see "Post-run fixes" below) |
| Harness-defect tasks, and results without them | `results/main/untestable.md` |
| Results set against each RQ prediction | `report/rq-findings.md` |
| Lab notebook: every decision, check and fix, dated | `report/notes.md` |
| Proposed follow-up experiment | `report/followup-translation-prompt.md` |
| Raw records of the main run | `runs/main/run-{1,2,3}/` (below) |

Each run directory holds one JSON line per step:

| File | One record per |
| :--- | :--- |
| `calls.jsonl` | LLM call: prompt, raw response, reasoning, token counts, timings |
| `annotations.jsonl`, `transpiles.jsonl` | RightTyper annotation, py2many translation |
| `evals.jsonl` | evaluation of (task, condition, configuration, run): outcome, first failing step, compile and test times, the compiler or test log |
| `header_check.jsonl` | program checked again with the header (sensitivity check) |
| `detections.jsonl` | Python-draft detector output for a thinking trace |

`runs/main/manifest.json` records, for every session, the git commit, config, model sha256, llama.cpp version, sandbox image id and tool versions.

## Level 1: reproduce every table and figure from the committed records

Needs Linux or macOS, Python 3.12 and a few GB of disk for the environment. No GPU, Docker or network beyond installing packages. This is the check most readers will want: everything in the report is computed from the committed records by the commands below.

```bash
git clone https://github.com/bythewhay/TermProject.git && cd TermProject
python3 -m venv .venv
.venv/bin/pip install -e . --group dev
```

Recompute the tables into a scratch folder and compare them with the committed ones:

```bash
P="--path runs/main/run-1 --path runs/main/run-2 --path runs/main/run-3"
.venv/bin/study analyze $P --out /tmp/repro/main
.venv/bin/study analyze $P --header-fix --out /tmp/repro/header-fix
.venv/bin/study classify-failures $P --out /tmp/repro/main
diff -r /tmp/repro/main results/main && diff -r /tmp/repro/header-fix results/header-fix && echo identical
```

The two `analyze` commands take a few minutes each (the bootstrap is the slow part), and the output should match the committed files byte for byte. Then regenerate the figures and the report:

```bash
.venv/bin/python report/writeup/make_figures.py     # figs/*.pdf and data/failure_steps.csv
cd report/writeup && latexmk -pdf main.tex          # needs a TeX Live install; bibliography in proposal/references.bib
```

The test suite runs without Docker as well; tests marked `sandbox` are skipped:

```bash
.venv/bin/pytest -q
```

## Level 2: compile and test the generated code again

Adds Docker and network access for building the sandbox image. Still no GPU. This re-runs the evaluation stage on the model's committed outputs: every program is compiled with g++ 13.3 (`-std=c++17 -O1 -g -fsanitize=address,undefined`) and run against its tests in a container with no network.

```bash
docker build -t transpile-study-sandbox:latest docker/sandbox
.venv/bin/pytest -q                                 # now including the sandbox tests, about 11 minutes
.venv/bin/study fetch                               # pinned benchmark sources into data/raw/
```

Evaluate a **copy** of a run, never `runs/main` itself:

```bash
mkdir -p runs/debug-replay && cp -r runs/main/run-1 runs/debug-replay/run-1
.venv/bin/study evaluate --path runs/debug-replay/run-1 --redo    # about 2 hours with one sandbox
.venv/bin/study analyze --path runs/debug-replay/run-1 --out /tmp/repro/replay
```

`--redo` archives the copied `evals.jsonl` and evaluates every program again. Outcomes should match the committed ones. Compile and test times will differ with the machine, so seconds per correct will not match exactly. The `debug-` prefix keeps the copy out of git.

The Dockerfile pins the base image by digest, every apt package and Python package, and the cppitertools commit. Ubuntu drops superseded package versions from its archive, so a later rebuild may fail on a pin. If it does, relaxing the pin gives a close but not identical toolchain, and the image id in `runs/main/manifest.json` identifies the one used.

## Level 3: run the whole experiment again

Adds an NVIDIA GPU with at least 10 GB, llama.cpp and the model file. This regenerates every LLM call.

1. **llama.cpp.** The main run used `version: 0.7.0-dev (build 11706, commit f74e2fa6a)`. Build that commit with CUDA, and point `llama_bin` in `configs/experiment.yaml` at it. Every session checks the first line of `llama version` against `llama_version` and refuses to start on a mismatch.
2. **The model.** `Qwen3-8B-Q4_K_M.gguf` from the Hugging Face repo `Qwen/Qwen3-8B-GGUF`, revision `7c41481f57cb95916b40956ab2f0b139b296d974`. Its sha256 is in `configs/models/qwen3-8b.yaml`, which also holds the path it is loaded from. Every session hashes the file and refuses to start if it differs.
3. **Data.** `study fetch`, then `study dataset` and `study check-harness`. These rebuild `data/tasks/`, which is committed, so `git diff data/tasks` shows whether the upstream sources still give the same task set.
4. **A smoke test**, a few minutes:

   ```bash
   .venv/bin/study start --run-id debug-01 --runs 1 --sample runs/pilot-01/sample.json --limit 3
   .venv/bin/study status --run-id debug-01
   ```

5. **The main run** under a new id, for example `replication`:

   ```bash
   .venv/bin/study start --run-id replication          # runs 1-3, then the analysis into results/replication/
   .venv/bin/study status --run-id replication         # progress and ETA; stop and resume are in the README
   ```

**Time.** About 16 GPU-hours of generation and 2 hours of evaluation per run, so about 54 hours for three runs. Thinking accounts for most of it. Generation can be stopped and resumed at any step.

**What to expect.** Each call has its own seed, but sampled output is not guaranteed to be identical across GPUs, drivers or builds, so individual answers will differ. The study measures this variation directly: its three runs differ by up to about 0.04 in pass@1 for the same condition and configuration (`results/main/performance.csv`, "per run" columns), and conclusions are drawn from the bootstrap CIs, which include it. A replication should reproduce the CIs' conclusions, not the exact numbers.

**The freeze.** A main run refuses to start, and stops before its next step, if `src/`, `configs/`, `prompts/`, `docker/`, `harness/`, `corrections/`, `data/tasks/` or `pyproject.toml` has uncommitted changes or changed since `start`. Run from a clean checkout of the commit you want to replicate.

## Post-run fixes and checks

Two harness errors were found after the main run. Both were fixed and the affected programs evaluated again, keeping the original records. The model's outputs were not regenerated, and every number in `results/main` and the report includes both fixes. Details are in `report/notes.md` under the headings given.

* **cppitertools include path** ("Harness error: cppitertools include path"). py2many's include path was one directory too high, so its programs failed to compile. Only A and A-oracle were affected. They were evaluated again with `study evaluate --redo`, and the original file is kept as `evals.<timestamp>.jsonl`.
* **File-size limit** ("Harness error: file size limit"). The sandbox limited files to 16 MB, which killed g++ on any program using `std::regex` (its `-g` assembly is about 26 MB). This affected 353 attempts of C0, B and B-oracle. The limit is now 256 MB, and `study evaluate --redo-harness-errors` evaluated only those attempts again, appending the new records to `evals.jsonl`. `study status` therefore reports 353 duplicate records for the main run, and the analysis keeps the latest record per attempt.

One sensitivity check is reported apart from the results as scored:

* **Missing headers** ("Header-fix sensitivity check"). C0's prompt starts with `#include<bits/stdc++.h>`, but the translation prompt has no headers, so many B and B-oracle translations fail to compile on a missing header. `study header-check` compiled every failed program again with the header first, and `study analyze --header-fix` produced `results/header-fix`. This does not change the frozen scoring. Report §3.4 discusses it.

Other rules a reviewer may want to know:

* **Defective tasks stay in.** 16 tasks have defective harnesses. They are kept and counted as failures, and `results/main/untestable.md` gives the headline results without them. No conclusion changes.
* **Corrected solutions.** 14 reference solutions and 9 HumanEval-X solutions were corrected, beside the published ones (`corrections/`, each edit with a note). The corrections are listed in `data/tasks/corrections.csv`.
* **The Python-draft detector** was checked once against 50 traces labeled blind (`taxonomy/detector/`). Its precision is 0.72 and its recall is essentially unmeasured (report §3.5).

## Where each result comes from

| Report item | File | Command |
| :--- | :--- | :--- |
| Table 2 (headline), Tables 3, 4 and 6 (RQ1–RQ3), Table 5 (stage-1 breakdown) | `results/main/{performance,rq1,rq2,rq3,breakdown}.csv` | `study analyze` |
| Tables 7, 8 and 10 (headers, §3.4) | `results/header-fix/` | `study analyze --header-fix` |
| Table 9 and §3.5 (Python-draft detector) | `results/main/python_drafts*.csv`, `taxonomy/detector/` | `study detect`, `study detector-eval`, then `study analyze` |
| Table 11 (pass@1 by dataset) | `results/main/performance.csv` (`subset` column) | `study analyze` |
| §3.6, tasks py2many can translate | `report/notes.md`, translatable-subset section | `make_figures.py` (`translatable_performance`) |
| Table 12 (harness defects) | `results/main/untestable.md` | `study classify-failures` |
| Table 13 (lower caps) | `results/main/caps.csv` | `study analyze` |
| Figure 4 (cost against accuracy) | `report/writeup/figs/cost_accuracy.pdf` | `make_figures.py` |
| Figure 5 (failure steps) | `report/writeup/figs/failure_steps.pdf`, `data/failure_steps.csv` | `make_figures.py` |
| Figure 6 (cost against accuracy, with headers) | `report/writeup/figs/cost_accuracy_headers.pdf` | `make_figures.py` |
