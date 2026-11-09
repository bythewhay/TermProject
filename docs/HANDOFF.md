# Handoff: the main run (written 2026-10-29)

This file is for a fresh agent session. Nicholas is starting the main run (plan Task 20) and wants an agent on hand to answer questions while it runs. Everything needed is here or in the files this points to; the earlier conversation is not needed.

**Your role:** answer questions, read status and logs, diagnose problems, and help with the decision after run 1. Don't start, stop, resume or delete runs, and don't commit, push or tag, unless Nicholas asks you to.

## Read these when a question needs them

| File | What it holds |
| :--- | :--- |
| `README.md` | Every command; "Starting, stopping and resuming" covers how the main run behaves, including the freeze checks |
| `design_doc.md` | The study design. §4.1 tasks, §4.2 conditions, §4.10 after-run checks, §5 metrics, §7 statistics, §8 compute budget, §13 open items and how each was resolved |
| `docs/superpowers/plans/2026-10-22-main-run.md` | The build plan. Task 20 is the main run; Tasks 21–23 have steps that run after it |
| `docs/superpowers/plans/2026-10-22-main-run-followups.md` | What has been done and verified, with dates; what is still open |
| `report/notes.md` | Every correction and finding, for the write-up, including the pilot-02 numbers |
| `docs/superpowers/specs/2026-10-28-corrected-solution-sets-design.md` | Why and how the corrected solution sets exist |

## The study

How much do tokens and time cost when an LLM reaches C++ through Python instead of writing C++ directly? Qwen3-8B (Q4_K_M GGUF, llama.cpp, RTX 3080 10 GB) solves 512 MultiPL-E C++ tasks (152 HumanEval, 360 MBPP).

Five conditions:
- **C0:** C++ directly.
- **A:** the model writes Python, which py2many translates.
- **B:** the model writes Python, then translates it itself.
- **A-oracle** and **B-oracle:** the same two translations, starting from the task's reference Python instead of the model's.

Three configurations: baseline, few-shot and thinking. Three runs. The headline measures are pass@1, tokens per correct solution and seconds per correct solution. RQ1–RQ3 are in design doc §2.

## Where things stand

- **Git:** `main` at `cdbc15b`, tagged both `main-run-frozen` and `detector-frozen`. `origin/main` and both tags on GitHub are at the same commit. Moving a tag now also means force-pushing it, so don't without Nicholas's go-ahead. The 592-test verification ran at `ec1c632`, whose frozen paths are identical; only the hand labels differ.
- **Re-freeze (2026-11-04, twice, before the main run started):** a detector bug was fixed, `study detector-label` was added, and the detector now reports region categories and inline Python. At `ec1c632`'s code, `.venv/bin/pytest -q` passed 592 tests, and `study dataset`, `study check-harness` and `git diff data/tasks` gave the results below. Nothing the main run's generation or evaluation uses changed, and the image was not rebuilt. See the followups file and the two "Python-draft detector" sections of `report/notes.md`.
- **Freeze (plan Task 19):** done and verified on 2026-10-29, at `e33da3c`:
  - the image was rebuilt;
  - `.venv/bin/pytest -q` passed 487 tests, sandbox tests included;
  - `study dataset` printed `kept 512 tasks; excluded 46`;
  - `study check-harness` printed `checked 512 tasks: 15 stub failures, 1 with contradictory asserts, 13 HumanEval-X non-passes, 9 of 9 corrected HumanEval-X solutions pass`;
  - `git diff data/tasks` was empty.
- **Main run (plan Task 20):** not started yet. Nicholas starts it.
- **Tasks 21–23** (failure classification, Python-draft detector): their code is built and tested. Their remaining steps run on the main run's output.

## The main run

**Start:** `.venv/bin/study start --run-id main`. In the background, it runs `run` then `evaluate` for run 1, then for run 2 and run 3, then `analyze` into `results/main/`. Closing the terminal doesn't stop it.

**Duration:** about 18 h per run, about 53 h for all three (design doc §8). Expected GPU time is about 14.5 GPU-hours per run.

**`start` refuses if:**
- any frozen path has uncommitted changes (the list is under "Don't touch during the run");
- the model file's sha256 or `llama version` differs from its pin;
- the run id `main` already has records.

**Watching it:**
- `.venv/bin/study status --run-id main` shows the process state, the current step, units and evals done per run, duplicates (expect 0), and an ETA.
- `tail -f runs/main/console.log` follows the pipeline's output.
- `runs/main/control.json` holds the status, current step, command and pid.

**Pausing and continuing:**
- `study stop --run-id main` finishes the step in flight and then exits, which can take up to about 3 minutes. Nothing is lost.
- `study stop --run-id main --now` kills it at once, along with the llama server and the run's containers. The step in flight is redone on resume.
- `study resume --run-id main` relaunches the same command and skips finished work. It is also the fix for a run that shows `died` (a crash or reboot), and for `failed` with "N evaluations failed; resume to retry".

**Don't touch during the run:**
- the frozen paths: `src/`, `configs/`, `prompts/`, `docker/`, `harness/`, `corrections/`, `data/tasks/` and `pyproject.toml`;
- the sandbox image, the llama.cpp build and the model file.

Before every step, the pipeline checks the frozen paths (committed or not), the image id, the llama version and the model hash. Any change stops the run as `failed`, and `resume` refuses it. The write-up can be edited and committed at any time: `README.md`, `design_doc.md`, `report/`, `proposal/` and `docs/`.

**Don't rebuild the image:**
- The current image id is `sha256:e2946a66…`.
- Every `docker build` gives a new id, even when every layer comes from cache, because Docker writes a new build-provenance record each time. A rebuild therefore stops the run.

**Keep the machine quiet:**
- Seconds per correct solution is a headline measure. Charged time includes prefill, decode, RightTyper, py2many and compilation.
- Heavy CPU or GPU work on the same machine inflates those numbers. That includes the test suite, other Docker jobs, other models, and games, since the display shares the GPU.
- If someone asks to run the tests during the run, point this out first.

## The decision after run 1

Two things were deliberately left open until run 1 is generated and evaluated, before runs 2 and 3 (design doc §4.10 and §13):
- the generation cap, `max_tokens: 16384`;
- the acceptance thresholds for the after-run checks.

**Timing:** `start` goes straight from run 1's evaluate into run 2, so the decision is made while run 2 is running, or after pausing it with `study stop`.

**Steps:**
1. Wait until `study status --run-id main` shows run 1's evals done, meaning evaluate-1 is finished.
2. Analyze run 1 on its own, into a separate directory: `.venv/bin/study analyze --path runs/main/run-1 --out results/main-run-1`. Run this way, it doesn't need Docker. It is a short CPU job, so it is fine during the run.
3. Do the after-run checks (plan Task 20 Step 2):
   - **No cached prompt tokens:** a hard requirement. Check with
     `.venv/bin/python -c "import json; c=[json.loads(l) for l in open('runs/main/run-1/calls.jsonl')]; print(len(c), sum(x['cached_tokens']>0 for x in c))"`.
     The second number must be 0.
   - **No duplicate records:** a hard requirement; `status` shows `duplicates: 0`.
   - **No evaluations left pending:** a hard requirement. Evals done must equal the total, and `results/main-run-1/completeness.csv` must show nothing missing.
   - **A-oracle matches earlier runs:** only possible from run 2 on (`determinism.csv`). In pilot-02, A-oracle was identical on all 60 tasks.
   - **Truncation in line with the pilot:** see the `truncation rate` columns of `results/main-run-1/performance.csv`. In pilot-02 (60 tasks), thinking C0 and baseline B-oracle each truncated 1 in 60, and every other cell was 0. `caps.csv` gives pass@1 and cost at simulated caps of 2k, 4k and 8k.
4. Nicholas decides the thresholds and whether 16,384 stands. Record the decision in design doc §13 and §4.10 and in `report/notes.md`. These are write-up files, so editing them doesn't disturb the run.

**If the cap has to rise:**
- That means changing `configs/experiment.yaml`, a frozen path, so run 1 and any of run 2 must be redone.
- `start` refuses an existing run id, so it would need a new run id, or removing `runs/main` (destructive: Nicholas's call), plus a new freeze commit and tag.
- Don't do any of this without Nicholas's explicit go-ahead.

## After the run finishes (status `finished`)

- **Plan Task 20, Steps 3–5:**
  - read `results/main/summary.md`;
  - Nicholas inspects by hand every task that fails everywhere and is not a harness-defect task;
  - check sizes with `du -sh runs/main/run-*/*.jsonl` (each `calls.jsonl` should be about 38 MB, under GitHub's 100 MB limit);
  - commit `runs/main` and `results/main`.
- **A newly found harness error:** it can be fixed only after the run, because the fix touches frozen paths. Then run `study evaluate --path runs/main/run-N --redo` for each run, run `study analyze` again, and record the error in `report/notes.md`.
- **Task 21:** `.venv/bin/study classify-failures --path runs/main/run-1 --path runs/main/run-2 --path runs/main/run-3 --out results/main`, then read every `other_compile_error` on those tasks.
- **Tasks 22–23:**
  - **Development set:** done. Nicholas labeled all 50 traces in `taxonomy/detector/dev`, and the rules are tuned on them. Don't report its precision or recall as results (`report/notes.md`). The labels and rules are tagged `detector-frozen`;
  - **Held-out set:** run `study detect` on each main run (CPU only, port 8092), run `study detector-sample` into `taxonomy/detector/heldout`, label the traces with `study detector-label` before seeing the detector's output, and run `study detector-eval` once.

  Only 2 of the 360 pilot traces are flagged, so precision will rest on very few traces, and recall will be the more informative number. Inline counts are exploratory. README.md has the exact commands.

## Facts questions are likely to need

**Task set:** 558 MultiPL-E C++ tasks, minus:
- 41 excluded by criterion (c), because their signature needs `std::any` or `std::optional`;
- 2 excluded by criterion (d), because no reference matches MultiPL-E's signature;
- 3 held out as few-shot examples.

That leaves 512.

**References:**
- MBPP references come from MBPP's *sanitized* release, the one MultiPL-E built its tests from.
- Criterion (b) is recorded, not applied. 14 published references fail MultiPL-E's typed Python tests (`data/tasks/reference_check.csv`).
- The runs use corrected references for those 14 (`corrections/references_corrected.yaml`), in A-oracle, B-oracle and the few-shot Python. Each entry says what changed and why.

**Defect tasks are kept and counted as failures. Never exclude them.**
- 15 harness-defect tasks have a test program that can't compile as published. Plus `HumanEval_92_any_int`, whose asserts contradict each other, that makes 16.
- Headline metrics are reported with and without them.
- The list is in `report/notes.md` ("Harness defects").

**HumanEval-X:**
- It validates the C++ harness: 139 of 152 tasks pass with the published solutions, 148 with the 9 corrected ones (`corrections/humaneval_x_corrected.yaml`).
- Four tasks still fail: `HumanEval_92`, `103`, `125` and `137`.
- It also supplies the few-shot C++ examples, unedited: `HumanEval_14_all_prefixes`, `HumanEval_28_concatenate` and `HumanEval_153_Strongest_Extension`.

**Corrected sets:** a corrected set sits beside the published set and never overwrites it. Its filename ends in `_corrected`, and every entry has a note saying what changed, why, and who changed it.

**Recorded corrections** (`data/tasks/corrections.csv`):
- "cppthon" fixed in 122 prompts;
- missing `typing` imports added in 9 tasks;
- a `::NAME` global reference in every harness.

**Sampling:** Qwen3's recommended settings.
- Thinking: temperature 0.6, top_p 0.95, top_k 20.
- Non-thinking: temperature 0.7, top_p 0.8, top_k 20.
- min_p is 0 in both.

**Server:** 20,480-token context, one slot, prompt cache off, port 8091.

**Pins:**
- the model: `Qwen/Qwen3-8B-GGUF`, revision `7c41481f…`, with its sha256 in `configs/models/qwen3-8b.yaml`;
- llama.cpp build 11706, commit `f74e2fa6a`;
- the sandbox base image digest, its apt packages and Python packages, and the cppitertools commit.

**Records:**
- `runs/main/run-<n>/calls.jsonl` holds one line per LLM call. It includes the token counts (prompt, completion, reasoning, output, cached), `truncated`, `finish_reason`, timings and `gpu`.
- The same directory holds `annotations.jsonl`, `transpiles.jsonl` and `evals.jsonl`.
- `runs/main/manifest.json` records the config, git commit, model hash, llama version and image id for each session.

## Still open (none of it blocks the run)

- **The proposal** (`proposal/`) is Nicholas's to edit. It still lists "its reference solution passes its own tests" as a selection rule, still gives the 474-task counts, and lacks a HumanEval-X citation.
- **Push:** `main` and the `main-run-frozen` tag are not pushed.
- **Plan checkbox:** Step 6 of Task 19 is done but not ticked in the plan (a write-up edit).
- **Course:** the deliverables and calendar dates (design doc §13).
- **Known edge cases that stay as they are,** listed at the end of the followups file.

## Rules that carry over

- **Defects stay in:** keep broken benchmark tasks as failures; never drop them from the set.
- **Decision labels:** decisions in the docs are marked **(Nicholas)** or **(Claude's call)**. A Claude's call can be overruled; a Nicholas decision is settled.
- **Code layout, for any code written after the run:** one folder per feature, its entry module at the top, and `components/` for code only that feature uses. A single top-level `shared/` holds code two or more features use. Features never import another feature's `components/`.
- **Testing:** fixes are test-first. The full suite is `.venv/bin/pytest -q`, which takes about 10 minutes and needs Docker. Not while the main run is going (see "Keep the machine quiet").
