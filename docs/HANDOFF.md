# Handoff: analysis, report and the header finding (written 2026-11-14)

This file is for a fresh agent session. It replaces the main-run handoff of 2026-10-29, which is in git history (`26cbde0`, `docs/HANDOFF.md`). Everything needed to continue is here or in the files this points to; the earlier conversation is not needed.

**Next step, chosen by Nicholas:** build a new run mode that regenerates only the translation calls (B and B-oracle) with a different translation prompt, reusing the main run's stage-1 Python. It is described under "Next: the translation-only run mode" below. Use the superpowers workflow (brainstorming → design doc → plan → TDD) as earlier sessions did.

**Your role:** don't start, stop, resume or delete runs, and don't commit, push or tag, unless Nicholas asks you to.

## The study in one paragraph

"The Python Detour": how much do tokens and time cost when an LLM reaches C++ through Python instead of writing C++ directly? Qwen3-8B (Q4_K_M, llama.cpp, RTX 3080 10 GB) solves 512 MultiPL-E C++ tasks (152 HumanEval, 360 MBPP).
* **Conditions:** C0 writes C++ directly. A has the model write Python (stage 1), which py2many translates. B has the model write Python and then translate it itself. A-oracle and B-oracle are the same two translations starting from the reference Python.
* **Configurations:** baseline, few-shot (three examples) and thinking. Three runs.
* **Headline measures:** pass@1, tokens per correct and seconds per correct, with paired bootstrap 95% CIs (2,000 draws, seed 680, tasks resampled with their runs).
* **RQs:** design doc §2. The proposal's predictions (`proposal/proposal.tex`, §Research questions) are the ones the report uses, since they were written before the run.

## Where things stand

**Git.** `main` is at `3a9b8f5` (held-out detector set scored), 6 commits ahead of `origin/main`, nothing pushed. Tags `main-run-frozen` and `detector-frozen` are both at `cdbc15b`, the commit the main run was generated from, which `origin/main` also points at. **Everything listed under "This session" is uncommitted.** When committing, leave `.claude/` out (it holds a local labeler preview config).

**Tests.** `.venv/bin/pytest -q` passed all 605 tests on 2026-11-14 with every change below in place (about 10.5 minutes; sandbox tests included).

**Lint.** `ruff check` on the changed analysis and evaluate modules shows 14 findings, all already there before this session (ISC004, I001, UP017). The new code adds none.

## This session, in order

1. **Held-out Python-draft detector set** (committed at `3a9b8f5`). Nicholas labeled 50 held-out traces blind, and the detector was scored once against them: precision 0.72 overall, 0.20 on C0, 0.75 on B and 0.92 on B-oracle. Recall is essentially unmeasured; the reweighted estimate of about 0.28 rests on a single false no. Five labels were revised after scoring to match earlier rulings. The revised labels give precision 0.64 and are reported only as secondary; the blind labels are kept in `labels_blind.csv`. The detector rules were not changed. Details: `report/notes.md`, "Python-draft detector: held-out set".
2. **Two missing comparison sets were added to the analysis:** B against A in RQ2, and the non-baseline configurations against each other (thinking against few-shot) in RQ3. Code is in `analysis/components/tables.py`, with tests in `tests/test_bootstrap.py`.
3. **"Tokens of a correct attempt"** (`metrics.mean_of_solved`) is a new column in `performance.csv`: the mean over solved attempts alone. It answers "how can A cost the most when py2many is free?". A correct A attempt is the cheapest of all (249 tokens at baseline against C0's 328), but only 13–15% of A attempts pass, so each success also carries about six failures' tokens. **Tokens per correct** is a run's total tokens, failures included, divided by its solved tasks.
4. **`report/rq-findings.md`** sets the results against each RQ prediction, with verdicts. Nicholas read it before the report started.
5. **Missing headers found** while drawing the failure-step figure (see the next section).
6. **Header check built and run:** `study header-check` and `study analyze --header-fix` produced `results/header-fix/`.
7. **`report/followup-translation-prompt.md`** designs a follow-up experiment with a clarified translation prompt. It also holds the cost estimate for a headers-only rerun.
8. **The LaTeX report:** `report/writeup/main.tex` builds a 9-page `main.pdf` in the style of Nicholas's CSCI 680 Assignment 1 report. It includes a section on the header-adjusted results.
9. **New prompt files**, not used by any run yet: `prompts/translate_py_cpp_headers.txt`, `translate_py_cpp_clarified.txt` and `translate_py_cpp_clarified_oracle.txt`.

## Results as scored (`results/main`, the official result)

Combined subset, mean of three runs.

| Configuration | Condition | pass@1 | Tokens per correct | Tokens of a correct attempt | Seconds per correct |
| :--- | :--- | :--- | :--- | :--- | :--- |
| baseline | C0 / A / B / B-oracle | 0.691 / 0.133 / 0.344 / 0.437 | 510 / 2,186 / 1,840 / 757 | 328 / 249 / 584 / 293 | 3.30 / 14.3 / 10.5 / 5.69 |
| few-shot | C0 / A / B / B-oracle | 0.680 / 0.146 / 0.624 / 0.754 | 1,901 / 7,334 / 3,613 / 1,606 | 1,268 / 1,042 / 2,190 / 1,139 | 3.10 / 11.9 / 5.69 / 4.08 |
| thinking | C0 / A / B / B-oracle | 0.790 / 0.145 / 0.615 / 0.670 | 3,869 / 16,240 / 8,090 / 4,205 | 2,677 / 2,016 / 4,763 / 2,863 | 33.9 / 141.2 / 69.1 / 37.0 |
| — | A-oracle | 0.195 | 0 | 0 | 4.36 |

**Verdicts as scored** (full text with CIs: `report/rq-findings.md`):
* **RQ1:** Python is cheaper to write than C++, by 1.3–1.4× in tokens per correct, and 95% of the difference is reasoning. The surprising outcome (only the output differs) is ruled out. There's no sign of Python drafting in C0 reasoning.
* **RQ2:** A costs 3.9–4.3× C0's tokens per correct. B costs more than C0 and is less accurate. B beats A: on seconds per correct in every configuration, and on tokens with few-shot and thinking (at baseline the token CI includes 0). Silent repair is rare (2–4%).
* **RQ3:** thinking costs more per correct than few-shot in every condition. Thinking wins on pass@1 only for C0. For translation, few-shot ties thinking (B) or beats it (B-oracle).

## The header finding and the header-adjusted results

**What's wrong.** C0's prompt is MultiPL-E's, which starts with `#include<assert.h>` and `#include<bits/stdc++.h>` (all 512 tasks, exactly those two lines), and the model copies those lines into its answer. The translation prompt (`prompts/translate_py_cpp.txt`) gives only the target signature. Assembly puts the harness's includes *after* the generated code (design doc §4.9), so a translation without a header fails to compile.

Compile errors whose log names a missing standard header (mostly `std::vector` and `std::string`), as a share of all attempts:

| Configuration | C0 | A | B | B-oracle |
| :--- | :--- | :--- | :--- | :--- |
| baseline | 0.5% | 19.7% | 32.8% | 32.7% |
| few-shot | 0.0% | 22.3% | 0.8% | 1.5% |
| thinking | 0.8% | 19.6% | 17.8% | 19.5% |

Few-shot is almost unaffected because HumanEval-X's C++ examples carry `#include` lines. A's missing headers are py2many's own omissions. A-oracle's share is 17.6%. Data: `report/writeup/data/failure_steps.csv`.

**The check.** `study header-check --path runs/main/run-N [--workers N]` compiled and tested again every program that had failed to compile in the main run, with `#include <bits/stdc++.h>` placed first:
* 6,204 programs over the three runs (2,075, 2,080 and 2,049). That covers every compile failure: none were skipped, and none failed in the adapter before compiling.
* Records are in `runs/main/run-*/header_check.jsonl`, with logs in `runs/main/run-*/header-check.log`. `evals.jsonl` is untouched.
* `study analyze --header-fix` lays these records over the run's evaluations, taking each checked program's outcome and its compile and test times from the check. Output is in `results/header-fix/`; its `summary.md` opens with a sensitivity-check banner.

**Caveats** (all stated in the report and in `report/notes.md`):
* This is a **sensitivity check, not the scoring track.** The frozen scoring rule (no repairs) stands, and `results/main` is still the result.
* It approximates a translation prompt that supplies the headers. With the header in its prompt, the model could also write different code.
* The check ran with 10 sandboxes in parallel, not one: run 1's first 82 checks used 4, then all used 10. Newly passing B and B-oracle programs compiled in a median 0.72 s against 0.67 s for passing programs in the main run (A 0.82 s against 0.62 s). That includes parsing the larger header. It is small next to 3–140 s per correct.

**Header-adjusted results**, combined subset, mean of three runs (as scored → adjusted):

| Configuration | Condition | pass@1 | Solved per run, adjusted | Tokens per correct | Seconds per correct |
| :--- | :--- | :--- | :--- | :--- | :--- |
| baseline | C0 | 0.691 → 0.696 | 351/354/364 | 510 → 506 | 3.30 → 3.29 |
| baseline | A | 0.133 → 0.176 | 91/86/94 | 2,186 → 1,645 | 14.3 → 11.1 |
| baseline | B | 0.344 → **0.646** | 334/332/327 | 1,840 → 977 | 10.5 → 5.80 |
| baseline | B-oracle | 0.437 → **0.767** | 397/391/390 | 757 → 431 | 5.69 → 3.45 |
| few-shot | C0 | 0.680 → 0.680 | 354/346/345 | 1,901 → 1,901 | 3.10 → 3.12 |
| few-shot | A | 0.146 → 0.187 | 94/95/98 | 7,334 → 5,722 | 11.9 → 9.64 |
| few-shot | B | 0.624 → 0.662 | 339/339/339 | 3,613 → 3,404 | 5.69 → 5.40 |
| few-shot | B-oracle | 0.754 → 0.778 | 400/396/399 | 1,606 → 1,556 | 4.08 → 4.02 |
| thinking | C0 | 0.790 → 0.798 | 404/408/413 | 3,869 → 3,830 | 33.9 → 33.6 |
| thinking | A | 0.145 → 0.200 | 102/101/104 | 16,240 → 11,791 | 141.2 → 102.9 |
| thinking | B | 0.615 → **0.782** | 398/402/401 | 8,090 → 6,365 | 69.1 → 54.5 |
| thinking | B-oracle | 0.670 → **0.863** | 440/439/446 | 4,205 → 3,264 | 37.0 → 28.8 |
| — | A-oracle | 0.195 → 0.246 | 126/126/126 | 0 | 4.36 → 3.70 |

**Paired comparisons, as scored → adjusted**, x − y with 95% CI:

| Comparison | Metric | As scored | Adjusted |
| :--- | :--- | :--- | :--- |
| baseline B − C0 | pass@1 | −0.348 [−0.393, −0.304] | −0.050 [−0.083, −0.016] |
| few-shot B − C0 | pass@1 | −0.057 [−0.091, −0.020] | −0.018 [−0.051, +0.015] |
| thinking B − C0 | pass@1 | −0.175 [−0.208, −0.141] | −0.016 [−0.035, +0.003] |
| baseline B − C0 | tokens / seconds per correct | +1,330 / +7.2 | +471 [387, 565] / +2.5 [1.8, 3.3] |
| few-shot B − C0 | tokens / seconds per correct | +1,713 / +2.6 | +1,500 [1,320, 1,690] / +2.3 [1.4, 3.5] |
| thinking B − C0 | tokens / seconds per correct | +4,221 / +35.2 | +2,540 [2,270, 2,830] / +20.8 [18.4, 23.5] |
| B − A, pass@1 | baseline / few-shot / thinking | +0.211 / +0.478 / +0.470 | +0.470 / +0.475 / +0.582 |
| B: few-shot − baseline | pass@1 | +0.280 [0.238, 0.326] | +0.016 [−0.015, +0.049] |
| B-oracle: few-shot − baseline | pass@1 | +0.317 [0.274, 0.361] | +0.011 [−0.015, +0.038] |
| B: thinking − few-shot | pass@1 | −0.008 [−0.055, +0.035] | +0.120 [0.085, 0.154] |
| B-oracle: thinking − few-shot | pass@1 | −0.084 [−0.126, −0.041] | +0.085 [0.058, 0.111] |
| B: thinking − few-shot | tokens / seconds per correct | +4,477 / +63.4 | +2,960 [2,550, 3,350] / +49.1 [45.1, 53.2] |
| B-oracle: thinking − few-shot | tokens / seconds per correct | +2,598 / +32.9 | +1,710 [1,500, 1,910] / +24.8 [22.7, 26.7] |
| A − C0, pass@1 | baseline / few-shot / thinking | −0.559 / −0.535 / −0.645 | −0.520 / −0.493 / −0.598 |
| A-oracle − B-oracle | baseline seconds per correct | −1.33 [−2.78, −0.14] | +0.25 [−0.58, +1.01] (now a tie) |

**Mechanism, as scored → adjusted:**
* **Lost in translation** (B attempts whose stage-1 Python passed but whose C++ failed): baseline 56% → 18% (673 → 217 of 1,194), few-shot 18% → 13% (201 → 144 of 1,142), thinking 29% → 9% (377 → 122 of 1,318).
* **Silent repair** (B passes although stage-1 Python failed): 2.0 / 4.3 / 1.9% → 4.7 / 4.8 / 2.4%.

**What changes in the verdicts once the headers are accounted for:**
* **RQ2:** B's accuracy deficit against C0 was almost entirely headers. B matches C0's pass@1 with few-shot and thinking, and is 0.05 below at baseline. It still costs more per correct in every configuration, so the detour still doesn't pay; it just stops losing accuracy. Thinking B-oracle (0.863) passes more often than thinking C0 (0.798); that is unpaired, with no CI computed.
* **RQ3:** few-shot's gain for translation was the headers its examples show. Few-shot now raises pass@1 in no condition, which meets the proposal's surprise for few-shot. Thinking gives the highest pass@1 for C0, B and B-oracle, as the proposal expected, and still costs more per correct than few-shot everywhere. For A, thinking's lead isn't significant.
* **RQ1:** unchanged. C0 and stage-1 Python barely move.
* **Remaining for a better prompt:** mainly cost. Thinking B still spends 2,540 more tokens and 20.8 more seconds per correct than C0.

## Where it is written up

| File | What it holds |
| :--- | :--- |
| `report/writeup/main.tex`, `main.pdf` | The report, 9 pages. §3.4 "Accounting for the missing headers" opens with Nicholas's phrasing: "Once accounting for the missing headers that would have been provided by the test harness…". Build with `latexmk -pdf main.tex` in `report/writeup/`; the bibliography is `../../proposal/references.bib`. `.gitignore` there drops the LaTeX aux files. |
| `report/writeup/make_figures.py` | Regenerates `figs/cost_accuracy.pdf`, `figs/failure_steps.pdf` and `data/failure_steps.csv` from `results/main` and the run records (`.venv/bin/python report/writeup/make_figures.py`, about 2 s). It uses the validated reference palette from the dataviz skill. |
| `report/rq-findings.md` | Results against each RQ prediction, as scored, with a missing-headers note in RQ2 and RQ3 and 4 gaps. It predates the header check, so the report and `notes.md` are more current. |
| `report/notes.md` | New section "Header-fix sensitivity check (2026-11-14)", plus the held-out detector section. |
| `report/followup-translation-prompt.md` | The follow-up design: question, predictions, the headers-only and clarified prompts, measures, threats, the rerun estimate, and "A cheaper first check", marked done. |
| `results/header-fix/` | The full analysis with the header fix laid over. |

**Things in the report for Nicholas to check:**
* The title block links `https://github.com/bythewhay/TermProject`, taken from the git remote. Remove it if the repository isn't public.
* The disclosure says the detector labels are Nicholas's and the 14 + 9 corrected solutions are Claude's one-line edits.
* The report's figure 1 and its RQ2/RQ3 subsections are as scored; §3.4 and the Discussion give the adjusted reading.

## Code changed this session (uncommitted)

* `analysis/components/tables.py`: `rq2_table` adds B vs A. `rq3_table` adds the non-baseline configurations against each other. `performance_table` adds "tokens of a correct attempt".
* `analysis/components/metrics.py`: `mean_of_solved`.
* `analysis/components/attempts.py`: `build_attempts(..., header_fix=False)` overlays `header_check.jsonl`.
* `analysis/report.py`: `write_analysis(..., header_fix=False)`, the summary note and banner, and the rq2/rq3 titles.
* `shared/records.py`: `HEADER_CHECK_FILE`. `eval_history` and `CPPITERTOOLS_MISSING` moved here from `analysis/components/attempts.py`, because evaluate now needs them too (the layout rule); `classify.py` and `record_tables.py` import them from shared.
* `shared/cpp.py`: `HEADER_FIX` and `with_header`.
* `evaluate/header_check.py`: new; `header_check_run`, resumable.
* `cli.py`: the `study header-check` command and `study analyze --header-fix`.
* **Tests:** `tests/test_header_check.py` (new). `tests/test_analysis.py` gains the overlay and `mean_of_solved` tests. `tests/test_bootstrap.py` gains the rq2/rq3 comparisons and the CLI `--header-fix` test; the analyze CLI test now expects `header_fix=False`. `tests/test_prompts.py` gains the follow-up prompt guard.
* **Prompts:** the three new files (next section).
* **Results:** `results/main/{performance,rq2,rq3}.csv` and `summary.md` regenerated; only new columns and rows were added, and every earlier value is unchanged. `results/header-fix/` is new.

## Next: the translation-only run mode

**Goal.** Regenerate only the B and B-oracle calls with a different translation prompt (first `translate_py_cpp_headers.txt`, later the clarified pair), keeping everything else fixed. B should translate the **same** input as main-run B: the main run's annotated, normalized stage-1 Python. Then each follow-up attempt pairs with a main-run attempt of the same task, configuration and run, and stage-1 cost is identical by construction.

**How generation works today (pointers):**
* `shared/units.py`: units are `(task, kind, config)` with kinds `C0`, `S1`, `BO` and `AO`. The `S1` unit's steps are `call:S1 → annotate:S1 → transpile:S1 → call:B`. `BO` is `annotate:reference → call:BO`. `next_step` resumes from the run's records.
* `run/orchestrate.py`: `RunExecutor` loads templates for `direct_cpp`, `stage1_python` and `translate_py_cpp` (line ~63). `TRANSLATION_INPUT = {"B": "annotate:S1", "BO": "annotate:reference"}` (line 37) names the step whose code each translation reads. `run_main` is the entry point; `study run` and `study start` call it.
* `shared/prompts.py`: `user_prompt` renders `templates["translate_py_cpp"]` for both B and BO. The clarified prompts differ between B and BO, so B-oracle needs its own template key (for example `translate_py_cpp_oracle`, defaulting to `translate_py_cpp`).
* `run/components/messages.py`: `few_shot_messages` renders the example turns with the same templates, so few-shot examples would pick up a new template too.
* The pilot runner (`pilot/run.py`) builds templates the same way.

**What the mode needs** (to be settled in brainstorming):
* **Source run.** Read B's input from the main run's `annotations.jsonl` (`annotate:S1`, keyed by task, config and run) and B-oracle's from `annotate:reference`. Don't call S1, RightTyper or py2many again. Decide whether to copy those records into the new run directory, or have the new run point at the source run in its manifest.
* **Which calls.** Only `call:B` and `call:BO`, for every task, configuration and run whose main-run S1 call produced code (`needs_b`). B is skipped where stage 1 was truncated or unextracted, as in the main run (thinking B has 1,529 calls, not 1,536).
* **Config.** A follow-up config file, so `configs/experiment.yaml` stays frozen, naming the translation template(s) and the source run. Tag each call with its prompt version or a template hash. Keep the model and llama.cpp pin checks, the seeds and the sampling.
* **Run directory:** for example `runs/followup-headers/run-{1,2,3}`. Never write to `runs/main`.
* **Evaluation and analysis.** `study evaluate` should work on the new runs, with C0, A and A-oracle absent or taken from the source run. For the paired comparison of follow-up B against main B, either extend `analyze` to compare two run sets, or build attempts from the follow-up's B and BO calls plus the source run's S1 costs.
* **Seeds.** `call_seed(task, kind, config, run)` gives the same seed as the main run. That's harmless, though with a different prompt it doesn't give matched samples.

**Cost estimate for a headers-only rerun** (from the main run's own records; also in the follow-up design):
* Generation: 22.1 GPU-hours (thinking 19.4, few-shot 1.5, baseline 1.2) for 9,216 calls.
* The include lines add a dozen or so prompt tokens. If the model copies them into its answer, that adds about the same number of output tokens per call, roughly 20 minutes over all calls. Thinking reasoning could shift by about ±10%, or ±2 hours.
* Evaluation: about 3.5 hours with one sandbox (main run: 3.2 hours for B and B-oracle).
* **Total:** about 25–26 hours, about 8.5 per run. Thinking alone is about 21 hours; baseline and few-shot together about 5.
* Without the reuse mode, a full run would also regenerate C0 and stage 1 (another 21.8 GPU-hours), and B would translate different Python.

**Expected result.** The header check above predicts it: B and B-oracle pass@1 near the adjusted values. Differences from those values would show how the header in the prompt changes the model's code beyond adding the lines.

## Still open

* **Commit everything from this session.** Only when Nicholas asks; leave `.claude/` out. `runs/main/run-*/header_check.jsonl` and the `header-check.log` files are new records and should be committed with the code that made them.
* **Report:** Nicholas to read it, check the items above, and decide on format details, since the course hasn't given a report page limit (design doc §13).
* **`report/rq-findings.md`** doesn't have the header-adjusted results; it is superseded by the report and `notes.md` for those.
* **Follow-up design open items:** pilot acceptance for the clarified prompt, and the size of the labelled deliberation sample.
* **Design doc §13 options**, still optional: a "think once" B variant, a contamination check, stronger tests (EvalPlus), and the signature effect.

## Rules that carry over

* **Defective tasks stay in as failures** (Nicholas's standing rule). Never exclude broken benchmark tasks; record them, mark them, and count them as failures. Headline metrics are also given without the 16 defect tasks.
* **The frozen scoring track stands.** No repairs to generated code. The header check is reported as a sensitivity check, separately.
* **Blind labels are the result.** Labels changed after seeing the detector are secondary, and the detector's rules are not tuned on the held-out set.
* **Predictions** are quoted from the proposal, not reworded to fit the results.
* **Code:** TDD (watch the test fail first, then run the full suite). The layout rule: a feature imports only `shared/` and its own `components/`, and `tests/test_layout.py` enforces it.
* **Dates:** absolute, never relative, in notes.
