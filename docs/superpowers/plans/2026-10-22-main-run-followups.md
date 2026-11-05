# Main Run — Open Follow-ups

What remains after building Tasks 1–16 and 21–23 of `2026-10-22-main-run.md`, as of 2026-10-24. The code is complete and reviewed; the items below either need Docker or the GPU to verify, or belong to the freeze (Task 19).

## Not yet run (needs Docker access, then the GPU)

The `docker` group exists but this user isn't in it, so every `sandbox`-marked test (28) has skipped and the image has never been built. To fix it, run `sudo usermod -aG docker $USER` and log in again; or, for the current session only, run `sudo setfacl -m user:$USER:rw /var/run/docker.sock`. Then, in order:

1. `docker build -t transpile-study-sandbox:latest docker/sandbox`, and note the image id.
2. Check the tool versions: `docker run --rm transpile-study-sandbox:latest py2many --version` (expect `0.9`), then `python3 -m righttyper --version` and `g++ --version`.
3. `.venv/bin/pytest -m sandbox -x -q -k "not build_dataset"`. Watch these first:
   - LeakSanitizer inside the container (`test_known_programs[pass]`). If LSan can't run, every passing program becomes `failed_test`.
   - the ASan, UBSan and timeout cases under g++ 13 (they were verified with the host's g++ 15 only);
   - RightTyper, py2many and the adapter tests.
4. `.venv/bin/study dataset`, which should keep 474 tasks (154 HumanEval, 320 MBPP). Then `.venv/bin/study check-harness`, which should report 15 stub failures. Commit `data/tasks/`.
   - Done 2026-10-25. All **474** tasks are kept. 32 references fail MultiPL-E's tests. Criterion (b) now records this in `data/tasks/reference_check.csv` instead of excluding them, so their attempts count as failures. A missing `typing` import that broke 9 more is fixed by a recorded correction.
   - `check-harness` reports 15 stub failures, plus `HumanEval_92_any_int`, whose asserts contradict each other: a 16th defect task.
   - See `report/notes.md` for both. Design doc §4.1 now describes criterion (b) as recorded, not applied (2026-10-28).
5. Finish pilot-01 with no GPU (plan Task 17): `.venv/bin/study run --run-id pilot-01 --sample runs/pilot-01/sample.json`, then `.venv/bin/study evaluate --path runs/pilot-01`, which must report 0 failed. Then `.venv/bin/study analyze --path runs/pilot-01 --sample runs/pilot-01/sample.json --out results/pilot-01`. Read the support, annotation (`missing > 0`) and adapter-diagnostic tables.
   - Done 2026-10-25, on all 60 sample tasks. 960/960 evaluations, 0 failed. Annotation is clean, and every A compile error also fails standalone, so those failures are py2many's.
6. GPU smoke test: `.venv/bin/study start --run-id debug-01 --runs 1 --sample runs/pilot-01/sample.json --limit 3`. Exercise `stop`, then `resume`, then `stop --now`. Afterwards check `nvidia-smi` for an orphaned llama-server and `docker ps --filter label=transpile-study.run=debug-01` for leftover containers.
   - Done 2026-10-25. `stop` finished the step in flight; `resume` continued at the first missing step; `stop --now` killed the llama server. No orphaned process or container remained, and the record files have no torn lines. The resumed run then finished run, evaluate and analyze.
7. pilot-02 (plan Task 18).
   - Done 2026-10-25: 2 h 3 min on all 60 sample tasks. See `report/notes.md`, "pilot-02: run-to-run variation". Task 18 Step 3: 3 runs (`runs: 3`), about 49 hours of wall time on 474 tasks.

## Findings to know before reading pilot results

- **py2many 0.9 fails on Tuple and lowercase-generic parameters by itself.** It emits `auto&` parameters, and for those tasks its C++ lacks headers and calls Python builtins. The adapter now passes `auto` and template parameters through, so the failure is py2many's and not ours.
- **Early detector numbers.** On pilot-01's thinking traces, with the rules not yet tuned: Python drafts in C0 0/60, B 7/60, B-oracle 13/60. **The B and B-oracle figures are wrong:** the detector never found the prompt's Python, so quotations counted as drafts (`report/notes.md`, "Python-draft detector: prompt parsing"). With that fixed, pilot-01 gives B 0/60 and B-oracle 2/60, still with untuned rules and no hand labels.
- **The answer extractor (`shared/extract.py`) recognises only plain ```` ``` ```` fences.** It has no `~~~` and no length-matched closing, so it disagrees with the detector on fence syntax. Extraction is frozen method and the pilot used it, so it was not changed.
- **The pilot-01 few-shot C++ examples had no `#include` lines.** The final `prompts/fewshot/examples.yaml` adds them, so few-shot prompts differ from pilot-01's.

## Before the freeze (plan Task 19)

Done 2026-10-25:
- The sandbox `docker run` adds `--cap-drop ALL --security-opt no-new-privileges`. A live test checks that the container has no capabilities and `NoNewPrivs: 1`. The LeakSanitizer canaries pass: a passing program still passes, and a new leak case is reported as `lsan`.
- Pinned:
  - the base image by digest;
  - the apt versions of the compiler, the sanitizer runtimes, Python, git and ca-certificates;
  - every Python package in `docker/sandbox/requirements.txt`;
  - the cppitertools commit.

  The rebuilt image has the same versions as the pilot image.
- The model is pinned: `Qwen/Qwen3-8B-GGUF` at revision `7c41481f…`, with the file's sha256. Every run session now hashes the file, about 1 s, and refuses a file or llama build that differs from its pin (`sha256` in `configs/models/qwen3-8b.yaml`, `llama_version` in `configs/experiment.yaml`). A model file swapped under the same path is now caught.
- `kill_containers` bounds both docker calls by `KILL_TIMEOUT_S`, and a hung engine exits with a message.
- The plan text now says that `CONDITIONS` and `eval_keys` live in `shared/records.py`, and that `write_analysis` takes `sample` and `limit`.

Task 19 Step 3 done 2026-10-25:
- the Qwen2.5 model configs are removed;
- `taxonomy/codebook.md` is marked obsolete;
- the README layout table and freeze text are current.

Step 4 done 2026-10-28:
- design doc §13 records "all tokens" as the headline token count, 3 runs, the pins, and the repo alignment (2026-10-25);
- sampling: Qwen3's recommended settings for each mode, as `configs/experiment.yaml` already has them;
- few-shot: the three hand-written examples already in `prompts/fewshot/examples.yaml`, which `study dataset` verifies against their harnesses (replaced by HumanEval-X's solutions on 2026-10-28, below);
- Decisions 1–20 are confirmed;
- the design doc follows the code: §4.1 (criterion (b) recorded, not applied; corrections; harness-defect tasks; HumanEval-X results), §4.3–4.5, §4.7, §4.10, §5, §8, §9, §11, and every §13 item that the plan settled.

Waiting on run 1 of the main run (design doc §4.10, §13): the generation cap and the acceptance thresholds for the after-run checks are confirmed once run 1 has been generated and evaluated, before runs 2 and 3.
- `study start --run-id main` goes straight from run 1's evaluate into run 2. Once `study status --run-id main` shows run 1 evaluated, analyze it on its own: `study analyze --path runs/main/run-1 --out <a separate directory>`. `study stop --run-id main` pauses at any point, and `study resume --run-id main` continues.
- `start` refuses a run id that already exists, so runs 2 and 3 must come from `resume` of the same run, not from a new `start --runs 2-3`.
- Changing `max_tokens` (or anything else under the frozen paths) after run 1 makes `resume` refuse, so raising the cap means discarding run 1. Write-up edits, including the design doc, don't affect resume.

Done 2026-10-28, before Step 5 (plan `2026-10-28-corrected-solution-sets.md`, spec `docs/superpowers/specs/2026-10-28-corrected-solution-sets-design.md`):
- every MBPP reference comes from MBPP sanitized, and the task set grows to **512** (152 HumanEval, 360 MBPP);
- 14 corrected references (`corrections/references_corrected.yaml`), which the runs use, and 9 corrected HumanEval-X solutions (`corrections/humaneval_x_corrected.yaml`), both beside the published sets;
- the few-shot C++ examples are HumanEval-X's: `HumanEval_14_all_prefixes`, `HumanEval_28_concatenate`, `HumanEval_153_Strongest_Extension`;
- `data/tasks/` regenerated; the design doc, notes and README follow.

Step 5 done 2026-10-29, at commit 291dad6:
- the image rebuilt with every layer cached (created 2026-10-25 10:16), so its contents are the pinned image's. Its id is now `sha256:e2946a66…`: each `docker build` writes a new build-provenance record, which changes the id even when nothing else changes. Don't rebuild between `study start` and the end of the main run; a new id stops the run and makes `resume` refuse;
- `.venv/bin/pytest -q`: 487 passed, sandbox tests included;
- `study dataset`: `kept 512 tasks; excluded 46`. `study check-harness`: `checked 512 tasks: 15 stub failures, 1 with contradictory asserts, 13 HumanEval-X non-passes, 9 of 9 corrected HumanEval-X solutions pass`. `git diff data/tasks` is empty.

Re-freeze, 2026-11-04, before the main run started and before any hand labels:
- the detector now finds the Python in translation prompts (`report/notes.md`, "Python-draft detector: prompt parsing"). The main run's generation, evaluation and analysis don't use the detector;
- `study detector-label` is new, `study detector-sample` also saves each trace's prompt and won't overwrite hand labels, and `taxonomy/detector/` holds the confirmed labeling guide and the blank development sample;
- `.venv/bin/pytest -q`: 517 passed, sandbox tests included. Afterwards, one line of the labeler page's text changed, and `tests/test_labeler.py` passed;
- `main-run-frozen` moved to this commit. `docker/`, `prompts/`, `configs/` and `data/tasks/` did not change, and the image was not rebuilt, so its id is still `sha256:e2946a66…`.

Second re-freeze, 2026-11-04, before the main run started: region categories, inline counts and the rules tuned on the development set (`report/notes.md`, "Python-draft detector: development set and categories"). The main run's generation and evaluation still don't use the detector; `analyze` only adds a table when detections exist.
- `study dataset`: `kept 512 tasks; excluded 46`. `study check-harness`: `checked 512 tasks: 15 stub failures, 1 with contradictory asserts, 13 HumanEval-X non-passes, 9 of 9 corrected HumanEval-X solutions pass`. `git diff data/tasks` is empty;
- `.venv/bin/pytest -q`: 592 passed, sandbox tests included;
- `main-run-frozen` moved to this commit. `docker/`, `prompts/`, `configs/` and `data/tasks/` did not change, and the image was not rebuilt, so its id is still `sha256:e2946a66…`.

Still open, not blocking the freeze:
- The proposal still lists "its reference solution passes its own tests" as a selection rule, still gives the 474-task counts, and lacks a HumanEval-X citation now that HumanEval-X supplies the few-shot examples (design doc §13, "Proposal disagreement"). Nicholas's edit.
- `HumanEval_71_triangle_area`, diagnosed 2026-10-28: HumanEval-X's solution doesn't round to 2 decimals as the prompt asks, and HumanEval-X's own tests allow an error of 0.01. With the rounding added, it passes MultiPL-E's harness. The harness is fine. The corrected solution is in `corrections/humaneval_x_corrected.yaml` and passes (done 2026-10-28).
- Course deliverables and calendar dates (design doc §13).

Known edge cases that stay as they are:
- an outer-timeout `SandboxError` is retried like any other (bounded cost);
- the run number is inferred from the `run-<n>` directory name;
- in a main run, the pipeline's analyze step needs Docker because of the per-step provenance check. `study analyze` run directly does not.
