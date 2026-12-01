# Writeup Notes

Running notes for the final report: changes made to the published benchmark, method decisions that differ from `design_doc.md`, and findings to report. Each entry says what was found, how it was checked, and where the change is made. Checks dated 2026-10-23 compiled MultiPL-E's harnesses with the host's g++ 15.2 (`-std=c++17 -fsyntax-only`); the sandbox's compiler will be pinned separately.

## Harness: functions named like std algorithms

**Finding.** Six kept tasks name their function after a standard-library algorithm: `mbpp_105_count`, `mbpp_292_find`, `HumanEval_126_is_sorted`, `HumanEval_35_max_element`, `HumanEval_69_search`, `HumanEval_34_unique`. MultiPL-E's test program refers to the function without qualification (`auto candidate = max_element;`). If the code under test contains `using namespace std;`, that reference becomes ambiguous with `std::max_element`, and the test program fails to compile ("unable to deduce 'auto' from 'std::max_element'") even when the solution is correct.

**Check.** All 474 harnesses that pass selection criteria (a), (c) and (d) were compiled against a stub of their published signature, preceded by `#include <bits/stdc++.h>` and `using namespace std;`. These six were the only tasks that failed for this reason. With the reference written as `::max_element`, all six compile and pass.

**Change.** Every harness refers to the function as `::NAME`. This edits MultiPL-E's test program, never generated code. It is applied by `study dataset` and listed per task in `data/tasks/corrections.csv`.

**Exposure.** Qwen3-8B wrote `using namespace std;` in 1 of 539 C++ answers in pilot-01. Every HumanEval-X reference solution has it, so without the change, harness validation would have reported four false failures.

The other three std-like names need no change: `HumanEval_23_strlen` (see below), `mbpp_126_sum` (there is no `std::sum`), and `mbpp_612_merge` / `mbpp_119_search` (excluded by criteria (c) and (d)).

## Adapter: namespace instead of `#define`

**Finding.** The design doc's adapter renames py2many's function with a preprocessor define. For an entry point such as `count`, the define also renames calls like `std::count(...)` inside the generated body, so correct py2many output fails to compile (verified with g++).

**Change.** The adapter wraps py2many's output in `namespace tool { … }`, with its `#include` lines kept above. A wrapper with the harness's exact signature calls `tool::NAME`. Generated code is still never edited. This also allows the generated function's name to differ from the harness's (next note), and it covers HumanEval-X's five misspelled function names (`filp_case`, `iscuber`, `solutions`, `get_matrix_triples`, `int_to_mini_romank`) during harness validation. Design doc §4.7 matches.

## Python and C++ function names differ for one task

`HumanEval_23_strlen`: the Python function is `strlen`, but the C++ function MultiPL-E's harness calls is `string_length`. It is the only task where the two names differ. Stage-1 extraction, RightTyper, and py2many use the Python name. C0, B, and B-oracle extraction and the harness use the C++ name. pilot-01 searched C++ answers for `strlen`; the task was not in the pilot sample, so no pilot result is affected.

## Harness defects: 15 tasks whose test program can't compile as published

**Finding.** In the same check, without `using namespace std;`, 15 kept tasks failed to compile against a stub of their own published signature:

| Cause | Tasks |
| :--- | :--- |
| A MultiPL-E `Union_…` type, defined only in the C0 prompt (12 tasks) | `HumanEval_103_rounded_avg`, `HumanEval_125_split_words`, `HumanEval_137_compare_one`, `mbpp_65_recursive_list_sum`, `mbpp_253_count_integer`, `mbpp_278_count_first_elements`, `mbpp_294_max_val`, `mbpp_297_flatten_list`, `mbpp_410_min_val`, `mbpp_419_round_and_sum`, `mbpp_462_combinations_list`, `mbpp_585_expensive_items` |
| `std::map<std::nullopt, std::nullopt>`, which is not a valid type | `mbpp_568_empty_list` |
| A parameter named `char` (a C++ keyword) in the published signature | `mbpp_230_replace_blank` |
| A malformed string literal in the test program (`""Python", "PHP", "Java""`) | `mbpp_563_extract_values` |

`study check-harness` on the 512-task set (2026-10-28) finds the same 15: none of the 38 tasks that joined with the MBPP sanitized references fails the stub compile.

**Decision.** These tasks stay in the experiment, so the reported costs include what each pipeline spends on them. Some can still pass. A C0 answer that copies the union definition from its prompt compiles, and so does any answer that renames the `char` parameter. B, B-oracle, and py2many never see the union definitions, and no answer can repair `mbpp_563`'s test program. After the runs, `study classify-failures` assigns every attempt on these tasks a cause from its compiler output, and the report gives the headline metrics both with and without them. None of the 15 were in the pilot-01 sample.

**A 16th defect: asserts that contradict each other.** `study check-harness` also compares every pair of asserts in a test program. `HumanEval_92_any_int`'s test program compiles but cannot be passed. The Python tests check `candidate(3, 4, 7) == True` and `candidate(3.0, 4, 7) == False`, which tell an int from a float. MultiPL-E's C++ signature takes three `float`s, so both become the same call (`float(3)` and `3.0f`) with opposite expected results. Of the 2,075 asserts in the 474 kept test programs, this is the only such pair, and it is still the only one in the 512-task set (2026-10-28). Whole-number float literals were compared by value, other text exactly. The task stays in the experiment and is treated like the other 15: `classify-failures` counts it among the defect tasks, and the report marks it. Unlike them, it was in the pilot-01 sample, so every pilot attempt on it failed regardless of the answer.

## Prompt correction: "cppthon"

MultiPL-E's C++ prompts say "cppthon" where the Python originals say "python", a side effect of MultiPL-E's language-name substitution. It occurs in 133 of the 558 prompts and in 122 of the 512 kept tasks (98 of the 474 before the task set grew), all of them MBPP (for example, "Write a cppthon function to identify non-prime numbers."). There are 139 occurrences: 123 in prose and 16 inside URLs.

`study dataset` replaces it with "C++" in prose and with "python" inside URLs, which restores the original links. Every change is listed in `data/tasks/corrections.csv`. Only C0 prompt text changes (in pilot-01 and pilot-02 this included the C0 few-shot example for `mbpp_62_smallest_num`, which is now an evaluated task); S1 prompts, translation prompts, signatures, and tests are unchanged.

The reason for the change: §4.8 requires the C0 and stage-1 prompts to differ only in the language. The misspelling also names Python in exactly the condition where spontaneous Python drafting is measured. pilot-01 used the uncorrected prompts on 11 of its 60 tasks, so the C0 comparison between pilot-01 and pilot-02 uses the other 49.

## Prompt correction: missing typing imports

**Finding.** Nine kept MBPP tasks have typed Python prompts that use `Union[...]` in the signature while importing only `List, Dict, Tuple` from `typing`: `mbpp_65_recursive_list_sum`, `mbpp_253_count_integer`, `mbpp_278_count_first_elements`, `mbpp_294_max_val`, `mbpp_297_flatten_list`, `mbpp_410_min_val`, `mbpp_419_round_and_sum`, `mbpp_462_combinations_list`, `mbpp_585_expensive_items`. Defining such a function raises `NameError`. The reference built from the prompt failed the same way, and so would any stage-1 answer that keeps the prompt's import line. All nine are among the 15 harness-defect tasks above. Across all 558 prompts, 33 use `Union`, `Optional` or `Any` without importing it. The other 24 are excluded by criterion (c) anyway.

**Change.** `study dataset` appends the missing names to the prompt's `from typing import` line, in both the stage-1 Python prompt and the reference built from it. It records each change as `typing_import` in `data/tasks/corrections.csv`. With the import added, all nine references pass their Python tests. This changes S1 prompt text for these nine tasks only. C0 prompts, signatures, and tests are unchanged. None of the nine were in the pilot-01 sample.

## MBPP references: the sanitized release, not the original (2026-10-28)

**Finding.** The study took MBPP reference code from MBPP's original release (`full.jsonl`), but MultiPL-E built its tests and typed signatures from MBPP's later "sanitized" release, in which MBPP's authors rewrote some task statements and tests. Two effects followed:
* **Selection.** Criterion (d) excluded 40 MBPP tasks because the original code's signature differs from the one the harness calls: in 24, the original takes a C-style length argument that MultiPL-E dropped (for example `kth_element(arr, n, k)`), and in 16 it uses another name. The sanitized release made the same changes, so with its code only 2 tasks fail (d): `mbpp_56_checks` and `mbpp_627_find_First_Missing`. The other 38 join the study. All 38 references pass their typed Python tests, and none of their harnesses fails the stub compile or has contradictory asserts.
* **References.** 18 original references failed MultiPL-E's tests only because the task changed under them; each sanitized solution passes. 8 return a bool instead of a message (`mbpp_16`, `285`, `406`, `433`, `434`, `454`, `643`, `756`; in `756` the task itself changed from "zero or one b" to "one or more b's"), 4 return the value instead of its `str()` (`75`, `117`, `438`, `757`), 3 return a different value (`130`, `436`, `452`), and 3 differ in input handling (`92` takes a number; `172` read past the end of the string; `631` returned before swapping underscores back).

Of the 289 MBPP references that already passed, 276 have identical code in both releases, and 13 change and still pass.

**Change.** `load_tasks` reads `data/raw/mbpp/sanitized.jsonl` for every MBPP task. The task set grows from 474 to **512** (152 HumanEval, 360 MBPP, after the few-shot change below). The decision is Nicholas's (spec `docs/superpowers/specs/2026-10-28-corrected-solution-sets-design.md`, §3).

## Reference check (criterion (b)): 14 published references fail, and the runs use corrected ones

**Finding.** `study dataset` runs each published reference against MultiPL-E's typed Python tests. 14 fail, because MultiPL-E rewrote the tests for typed signatures that translate to C++:
* the signature says `List`, the tests now expect lists, and the code returns tuples (10): `mbpp_255`, `257`, `259`, `310`, `401`, `417`, `444` (a `str()` of tuples), `445`, `560`, `783`;
* the signature says `bool`, the tests now say `== True`, and the code returns a regex match object (3): `mbpp_737`, `787`, `794`;
* `HumanEval_151_double_the_difference` takes `List[float]`, MultiPL-E rewrote its test inputs as floats (`[5, 4]` became `[5.0, 4.0]`), and the canonical solution decides "is an integer" by looking for a `.` in `str(i)`, so it returns 0 instead of 25.

Every test program can be passed: each corrected reference passes.

**Change.** Each of the 14 gets one hand edit, made by Claude and listed with a note in `corrections/references_corrected.yaml`: the tuples become lists (`560` returns `sorted(...)`, because its set has no order and the tests expect ascending order), the match is wrapped in `bool(...)`, and `HumanEval_151` checks `i == int(i)`. The published references stay as `reference_python` in `data/tasks/tasks.jsonl`, and the corrected ones sit beside them as `reference_python_corrected`. A-oracle, B-oracle, and the few-shot Python examples start from the corrected reference. `data/tasks/reference_check.csv` records both outcomes: 498 pass and 14 fail as published, and all 14 corrected pass. `study dataset` stops if a corrected reference fails. The never-solved table no longer marks these tasks.

**Pilot exposure.** Five pilot tasks now have a different oracle input, so their pilot A-oracle and B-oracle results don't carry over: `mbpp_406_find_Parity`, `mbpp_631_replace_spaces` and `mbpp_783_rgb_to_hsv` (A-oracle failed all three in both pilot runs), and `mbpp_478_remove_lowercase` and `mbpp_628_replace_spaces`, whose sanitized code differs.

## HumanEval-X validation: published and corrected solutions (2026-10-28)

**Finding.** HumanEval-X's solutions pass HumanEval-X's own tests on 154 of 155 tasks (`HumanEval_137_compare_one` needs `boost/any.hpp`). With the adapter, 139 of the 152 evaluated HumanEval harnesses accept the published solution. Of the other 13:
* 4 are harness-defect tasks (`HumanEval_92`, `103`, `125`, `137`), which no solution can pass;
* 8 use a container the adapter cannot convert: a `vector` where MultiPL-E uses a `std::tuple` (`HumanEval_8`, `20`, `87`, `107`, `112`, `127`, `155`), or `map<char,int>` for `map<string,long>` (`111`);
* `HumanEval_71_triangle_area` doesn't round the area to 2 decimals as the prompt asks. HumanEval-X's own tests allow an error of 0.01, and MultiPL-E's compare the rounded value exactly. With `return round(area * 100) / 100;` it passes MultiPL-E's harness under the full sanitizer flags, so the harness is fine.

**Change.** `corrections/humaneval_x_corrected.yaml` holds 9 corrected solutions, made by Claude, each with a note. Each is HumanEval-X's text with only the container lines (or `HumanEval_71`'s rounding) changed. `study check-harness` checks them beside the published ones (`humaneval_x_corrected_outcome`): all 9 pass, so 148 of 152 validate, leaving the 4 defect tasks.

## Few-shot examples from HumanEval-X (2026-10-28)

**Change.** The C++ few-shot examples were written by Claude in an earlier session. They now come only from HumanEval-X, as its declaration plus canonical solution, unedited. `HumanEval_14_all_prefixes` was kept, and `HumanEval_28_concatenate` and `HumanEval_153_Strongest_Extension` were drawn with `random.Random(680)` from the 34 other eligible tasks (spec §1 has the list and the rule). `mbpp_62_smallest_num` and `mbpp_88_freq_count` return to the evaluated set, and the two drawn tasks leave it. `study dataset` refuses an example whose text differs from HumanEval-X's.

**Effects.** HumanEval-X uses `int` where MultiPL-E uses `long`, so no example shows a `long` signature, though most MBPP tasks use one. Its boilerplate `#include` lines (some unused) and `using namespace std;` stay, which may lengthen few-shot outputs. The few-shot prompts differ from both pilots', so no pilot few-shot number carries over.

## pilot-02: run-to-run variation

pilot-02 is run 2 on pilot-01's 60-task sample. It uses the same sampling settings, llama.cpp build, server flags and model file, with a different seed per call. It took 2 h 3 min in two sessions:
* 1 h 55 min on 57 tasks, while the 32 reference-check tasks were briefly excluded;
* 8 min for the three of them that are in the sample.

Generation took most of it, evaluation 15 min. Its LLM time scales to 13.4 GPU-hours per run on 474 tasks (thinking 11.9, baseline 1.0, few-shot 0.5), in line with design doc §8 (12.9). Results are in `results/pilot/` (both runs), `results/pilot-01/`, and `results/pilot-02/`.

**Unchanged prompts vary little.**
* Stage-1 Python pass rate: 0.750 and 0.733 (baseline). It is the same in both runs for few-shot (0.733) and thinking (0.817).
* A: 0.100 and 0.083 (baseline), and 0.117 in both runs (thinking).
* B: 0.350 in both runs (baseline), and 0.583 and 0.600 (thinking).
* B-oracle (thinking): 0.583 in both runs.
* A-oracle is deterministic: annotated code, py2many output, and outcome are identical on all 60 tasks.
* Tokens and seconds per correct move by under 10% for thinking B and both oracle conditions. They move by up to 20% for baseline A, which has only 5–6 solved attempts per run.

**C0 on the 49 tasks whose prompt never said "cppthon"** (Decision 17): baseline 34/49 then 31/49, and thinking 38/49 then 33/49. All 8 changed tasks went from pass to fail. Their C0 prompts are byte-identical across the runs, and the failures vary:
* missing `#include`s;
* one thinking trace that hit the 16,384-token cap;
* one out-of-range exception;
* wrong answers.

A single run's C0 pass@1 can therefore move by 6–10 points on a sample of this size.

**Few-shot is not comparable across the pilots.** pilot-02's few-shot C++ examples have `#include` lines, which pilot-01's lacked, so pilot-01's few-shot C++ numbers measure the missing headers. pilot-02 is the only few-shot baseline. With the headers added:
* few-shot C0 rose from 0.133 to 0.633;
* few-shot B rose from 0.117 to 0.633, now above baseline B (0.350);
* few-shot B-oracle rose from 0.200 to 0.683.

Wall seconds per attempt exist only for pilot-02, because pilot-01's calls predate the `started_at` field.

**Decision.** The main run uses 3 runs (design doc §7). Where prompts are unchanged, run-to-run spread is small, and the bootstrap resamples tasks, so the 474 tasks narrow the intervals more than extra runs would. Each run is about 16 hours of wall time (13.4 GPU-hours of LLM time), so 3 runs take about 49 hours. On the 512-task set (2026-10-28), that becomes about 18 hours per run (14.5 GPU-hours), and about 53 hours for 3 runs.

## Python-draft detector: prompt parsing (2026-11-04)

Found when drawing the first labeling sample, before the main run and before any hand labels. The detector never found the Python in a translation prompt. The prompt's sentence "in one \`\`\`cpp code block" looks like a fence opener, so the fence pattern paired the wrong fences and missed the ```` ```python ```` block. This happened on all 240 thinking-mode translation calls in pilot-01 and pilot-02 (run 2). With nothing to compare against, every line of Python counted as new, so **quoting the prompt counted as drafting**. The tests missed it because their prompt did not contain that sentence.

The fix requires a fence to start its line, and the tests now use `prompts/translate_py_cpp.txt`. Traces flagged, before and after, with the rules not yet tuned and no hand labels:

| Run | B | B-oracle |
| :--- | :--- | :--- |
| pilot-01 | 7/60 → 0/60 | 13/60 → 2/60 |
| pilot-02 (run 2) | 7/60 → 1/60 | 12/60 → 1/60 |

In total, 39 of 240 traces became 4 of 240. The main run's generation, evaluation and analysis don't use the detector, and calls record their prompts, so no other result changes. `runs/pilot-01/detections.jsonl` predated the fix and is kept as `detections-before-prompt-fix.jsonl`, because `study detect` would otherwise treat those calls as done.

**Consequence for validation (§6.3).** Flagged traces are much rarer than the sampler's 50% share assumed, so the development set can't be half flagged, and precision will rest on few traces.

## Python-draft detector: development set and categories (2026-11-04)

Nicholas labeled all 50 development traces before seeing the detector's verdicts. Nicholas also decided that quoting Python only references the source, so it isn't a draft, and that the detector should report what kind of Python a trace holds as well as yes or no (design doc §6.3, step 5).

| Detector against the labels | True yes | False yes | False no | True no | Precision | Recall |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Before tuning | 2 | 3 | 1 | 44 | 0.40 | 0.67 |
| After tuning, `mbpp_389` treated as no | 2 | 0 | 0 | 48 | 1.00 | 1.00 |

**The tuned numbers are not a result:** the rules were tuned on these same traces, and only 2 of them are true drafts. Only the held-out set can report precision and recall.

* **The three false yeses:** two were Markdown bullet lists (`HumanEval_132` C0, `mbpp_470` B), and one was a quotation with `...` lines (`mbpp_628` B-oracle). The rules now handle both.
* **`mbpp_389` C0:** it was first labeled yes with `draft;pseudocode`, undecided. It mixes Python-like lines with `for i from 2 to n:`, so it doesn't parse as Python, and Nicholas decided it counts as not a draft.
* **Corrected code:** both true drafts are in B-oracle traces, and both are edited copies of the prompt's Python. No translation trace in this set held an entirely new Python draft.

With the tuned rules, 2 of the 360 thinking traces in the pilots are flagged (both B-oracle), down from 5. The held-out sample's flagged share will be small, so its precision will rest on very few traces. Its recall is the more informative number.

**Inline Python.** Nicholas went back over the 19 traces with an `inline` tick and added a `new-inline` note to 12. Whether a trace has any `inline_new` fragment, against those notes:

| Inline rules | Both | Detector only | Note only | Neither | Precision | Recall |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| First version | 6 | 1 | 6 | 37 | 0.86 | 0.50 |
| After tuning on these notes | 9 | 0 | 3 | 38 | 1.00 | 0.75 |

Tuning fixed a comprehension pattern that spanned sentences of prose and added `split()`, three-argument `pow` and negative indexes. The detector found only both-language or non-code fragments on the 3 remaining traces (`mbpp_229` B-oracle, `mbpp_470` B, `mbpp_59` C0), such as `arr[1]`, `test_tup[0]` and `n(3n - 2)`.

**Labels changed after seeing the detector.** Nicholas then removed the `new-inline` note from those 3 traces, deferring to the detector, since the guide says fragments like these don't get the note. The detector and the notes now agree on all 50 traces, but that agreement is not independent, so the table above keeps the numbers from before the change. `has_draft` labels were not affected by this.

These numbers come from the traces the rules were tuned on, at trace level, so they aren't a result. `inline_new` is best read as a lower bound, and inline counts stay exploratory. The held-out set gives the first independent check.

## Harness error: cppitertools include path (found after the main run, 2026-11-09)

**Finding.** py2many's C++ for a `range()` loop includes `<cppitertools/range.hpp>`. The sandbox image clones the cppitertools repository to `/opt/include/cppitertools`, so the header is at `/opt/include/cppitertools/cppitertools/range.hpp`, but `configs/experiment.yaml` passed `-I/opt/include`, one directory too high. Every A and A-oracle program that uses cppitertools failed to compile with `cppitertools/range.hpp: No such file or directory`. C0, B and B-oracle are written by the model and never include it. Found while explaining A's low pass@1: it was the most common first compile error for A and A-oracle.

**Exposure.**

| Run | Programs failing on the include, of A and A-oracle's | A baseline | A few-shot | A thinking | A-oracle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| main run 1 | 335 of 2048 | 84 | 78 | 78 | 95 |
| main run 2 | 350 of 2048 | 89 | 79 | 87 | 95 |
| main run 3 | 359 of 2048 | 96 | 84 | 84 | 95 |
| pilot-01 | 33 of 240 | 9 | 8 | 6 | 10 |
| pilot-02 (run 2) | 30 of 240 | 7 | 7 | 6 | 10 |

None of run 1's 201 A and A-oracle passes uses cppitertools. **The pilots missed it:** the error was in both pilots' records, but py2many's output is expected to fail to compile for reasons of its own (missing headers, Python builtins), so it was taken for one of those. No test compiled py2many output that uses cppitertools.

**Check.** In the sandbox image, a two-line program including `<cppitertools/range.hpp>` fails with `-I/opt/include` and compiles with `-I/opt/include/cppitertools`. Run 1's 335 affected programs, recompiled on their own (`-fsyntax-only`) with the corrected flag: 152 compile (A baseline 38, few-shot 40, thinking 31, A-oracle 43), and 183 fail on py2many's own errors (e.g. `None` or `Union` not declared, a missing `;`). Whether the 152 pass the tests is known only after re-evaluation.

**Change.** `py2many_flags` is `-I/opt/include/cppitertools`. Two sandbox tests cover it: a py2many-style program using `iter::range` passes the adapted harness and compiles on its own, and py2many's real output for `HumanEval_31_is_prime`'s reference passes end to end. Generation is unaffected, so only evaluation is redone (`study evaluate --redo` on each main run, then `study analyze`). The records from before the fix are committed and kept as `evals.<timestamp>.jsonl`.

**Compile times for the re-evaluated programs (Nicholas).** Analysis takes compile and test times from a key's original evaluation (Decision 20). For these programs, the original compile time is the 0.02 s it took to fail on the `#include` (run 1 median), against a 0.57 s median for A and A-oracle programs that compile and pass, so keeping it would undercharge A and A-oracle by about 0.55 s for each affected program. Decision: these 1044 programs take the redo's compile and test times. An evaluation whose log shows a missing cppitertools header is never a key's original (`eval_history`, test `test_an_original_that_failed_on_the_cppitertools_include_gives_no_times`). Every other key keeps its original times. The redo ran with one worker, as the main run did, and no other study job ran during it. Seconds per correct (combined, 3-run mean), before the fix, after it under Decision 20 unchanged, and after it with this decision: A baseline 23.14, 13.60, 14.33; A few-shot 18.76, 11.32, 11.95; A thinking 211.8, 140.6, 141.2; A-oracle 5.84, 3.80, 4.36. `results/main` is the analysis with this decision.

**Re-evaluation (2026-11-09).** After the fix (`3eccc21`) the full suite passed (594 tests), and `study evaluate --redo` ran on all three main runs (13:01–19:31, no evaluation left unrecorded; output in `runs/main/redo.log`). Only A and A-oracle outcomes changed: of the 1044 programs that had failed on the include, 353 now pass, 86 fail a test and 19 stop on a sanitizer error, and none fails on the include. Not one C0, B, B-oracle or stage-1 Python outcome changed. Their median compile time in the redo is 0.52 s.

| Combined, 3-run mean | pass@1 before | pass@1 after | tokens per correct before | after |
| :--- | :--- | :--- | :--- | :--- |
| A baseline | 0.078 | 0.133 | 3,721 | 2,186 |
| A few-shot | 0.088 | 0.146 | 12,160 | 7,334 |
| A thinking | 0.096 | 0.145 | 24,459 | 16,240 |
| A-oracle | 0.127 | 0.195 | 0 | 0 |

**A-oracle determinism after the fix.** py2many's text still differs across runs on the same 4 tasks (declaration order), and the outcome now differs on one, `mbpp_463_max_subarray_product`: failed test in run 1, UBSan signed overflow in runs 2 and 3. py2many redeclares `max_ending_here` and `min_ending_here` inside an `else` branch, shadowing the outer variables, and then reads them uninitialized, so the result depends on stack layout, which the declaration order changes. It fails in every run, so pass@1 is unaffected.

## Python-draft detector: held-out set (2026-11-13)

Nicholas labeled all 50 held-out traces (`taxonomy/detector/heldout`, drawn from the three main runs at `c62a1fd`) without seeing the detector's verdicts. The labels were then fixed (sha256 `9634427e…5314`, 2026-11-13 21:45 EST, kept as `labels_blind.csv`), and `study detector-eval` ran once on them, with the frozen rules (`detector-frozen`).

| Detector against the blind labels | True yes | False yes | False no | True no | Precision | Recall (raw) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Held-out, all kinds | 18 | 7 | 1 | 24 | 0.72 | 0.95 |
| C0 | 1 | 4 | 1 | 8 | 0.20 | 0.50 |
| B | 6 | 2 | 0 | 9 | 0.75 | 1.00 |
| B-oracle | 11 | 1 | 0 | 7 | 0.92 | 1.00 |

**These blind numbers are the result.** The revised labels below were changed after seeing the detector, so they aren't independent of it.

**The raw recall is not the detector's recall.** The sample over-samples flagged traces: 25 of the 97 flagged traces in the main runs, but only 25 of the 4504 unflagged ones. The 25 flagged traces were drawn uniformly, so 0.72 estimates precision over all flagged traces. Recall has to be reweighted: about 70 true drafts among the flagged traces (97 × 18/25) against about 180 missed (4504 × 1/25) gives a recall of about 0.28. That estimate rests on the one false no, and with none it would be 1.0. So the held-out set measures precision but barely constrains recall.

**False yeses against the blind labels.**
* **C0, 4 traces:** short runs of 2 to 8 lines that aren't Python but parse as Python. These are a case split (`if n is even: m*(m+1)`), a value table (`0 | 0`), a Roman-numeral table (`X = 10`) and C++ written as steps (`first_str = get<0>(tuple)`, a chained comparison to the parser). Four of the five flagged C0 traces in the sample are false, so the C0 draft rate (RQ1) in `results/main` overstates C0 drafting.
* **B and B-oracle, 3 traces:** a copy of the prompt's Python with a small change. `mbpp_468` B-oracle changes `j = j + 1` to `j += 1`. `mbpp_123` B drops the type hints from a `def` line. `HumanEval_96` B adds `else:` and `...` to elide the rest of the function.

**False no against the blind labels.** `mbpp_245` C0 has two numbered steps that mix Python lines (`inc[i] = max(inc[i], inc[j] + arr[i])`, `if arr[j] < arr[i]:`) with `for j from 0 to i-1:`, so they don't parse as Python.

**Nicholas's observations from labeling.**
* An edited copy is often the prompt's Python with the parts that don't matter to the current train of thought removed or elided with `...`, rather than changed logic (`mbpp_440` B-oracle, `mbpp_256` B-oracle).
* The model drafted Python in direct-to-C++ (C0) traces when the prompt mentioned Python. The prompt of `mbpp_738_geometric_sum` C0 carries MBPP's link to a w3resource Python exercise. Nicholas noted the model may have recalled the solution from that source.
* Some labels are hard calls, so the detector isn't expected to be exact.

**Labels changed after seeing the detector.** Reviewing the disagreements showed that some blind labels contradicted Nicholas's earlier rulings or each other, so Nicholas brought them in line (each row's `notes` records the change):

| Trace | Blind | Revised | Reason |
| :--- | :--- | :--- | :--- |
| `mbpp_245` C0 | yes | no | Python lines mixed with `for j from 0 to i-1:`. That is the mixed-pseudocode ruling, as for `mbpp_389` in the development set |
| `mbpp_635` B | yes | no | Only type hints and tuple parentheses dropped, as in `mbpp_123` B (no) |
| `mbpp_440` B-oracle | yes | no | `re.finditer(...)`, an inline `...` elision with everything else copied |
| `mbpp_256` B-oracle | yes | no | `for num in ...:` and `for i in ...:`, plus two prompt lines joined into one, with everything else copied |
| `HumanEval_96` B | no | yes | `else:` is a line the prompt doesn't have, so under the `...` ruling the normal rule applies |

Some calls stayed as labeled. The four C0 false yeses are not code-like steps, so they aren't Python even though they parse, and `j += 1` for `j = j + 1` is trivial. `mbpp_422` B-oracle stays yes: its region, `for i in 1..n:` followed by `sum += i**3`, looks like mixed pseudocode, but `1..n` parses as `(1.).n`, and under the guide pseudocode that is valid Python counts as Python. The guide now records all of these as rulings dated 2026-11-13.

| Detector against the revised labels | True yes | False yes | False no | True no | Precision | Recall (raw) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Held-out, all kinds | 16 | 9 | 0 | 25 | 0.64 | 1.00 |
| C0 | 1 | 4 | 0 | 9 | 0.20 | 1.00 |
| B | 6 | 2 | 0 | 9 | 0.75 | 1.00 |
| B-oracle | 9 | 3 | 0 | 7 | 0.75 | 1.00 |

The changes lowered precision. The detector's rules count an inline `...` elision or a dropped type hint as a change, so they flag the traces that the revision moved to no. With no false noes, the recall estimate is 1.0, but 0 misses in 25 unflagged traces allows a miss rate of up to about 11% (one-sided 95%), or about 500 missed drafts against about 62 found. So recall stays essentially unmeasured.

The detector's rules were not changed. Tuning them on these traces would end the held-out set's use as a test.

## Header-fix sensitivity check (2026-11-14)

*The numbers in this section predate the file size limit fix; see "Harness error: file size limit" (2026-11-30) below.*

**Finding.** C0's prompt is MultiPL-E's, which starts with `#include<assert.h>` and `#include<bits/stdc++.h>`, and the model copies those lines into its answer. The translation prompt gives only the target signature, and assembly puts the harness's includes after the generated code (design doc §4.9), so a translation that leaves out a header fails to compile. Compile errors whose log names a missing standard header are 32.8% of all baseline B attempts and 32.7% of B-oracle's, 17.8% and 19.5% under thinking, 0.8% and 1.5% under few-shot (HumanEval-X's examples carry `#include` lines), and at most 0.8% for C0. py2many leaves out headers too (A 20–22%, A-oracle 18%).

**Check.** `study header-check` compiled and tested every main-run program that had failed to compile again, with `#include <bits/stdc++.h>` first: 6,204 programs over the three runs (2075, 2080, 2049), every compile failure, none skipped. Records are in `runs/main/run-*/header_check.jsonl`; `evals.jsonl` is untouched. `study analyze --header-fix` lays them over the run's evaluations (`results/header-fix/`). It ran with 10 sandboxes in parallel, not one: the median compile time of a newly passing program is 0.72 s for B and B-oracle against 0.67 s for passing programs in the main run (A 0.82 against 0.62), which includes parsing the larger header. **This is a sensitivity check, not the scoring track.** The frozen scoring rule (no repairs) stands, and `results/main` is still the result. It also stands in for a prompt fix only approximately: with the header in its prompt, the model's answers could differ in other ways.

**Results (combined, 3-run mean, main → header fix).**

| Condition | baseline pass@1 | few-shot pass@1 | thinking pass@1 | thinking tokens per correct |
| :--- | :--- | :--- | :--- | :--- |
| C0 | 0.691 → 0.696 | 0.680 → 0.680 | 0.790 → 0.798 | 3,869 → 3,830 |
| A | 0.133 → 0.176 | 0.146 → 0.187 | 0.145 → 0.200 | 16,240 → 11,791 |
| B | 0.344 → 0.646 | 0.624 → 0.662 | 0.615 → 0.782 | 8,090 → 6,365 |
| A-oracle | 0.195 → 0.246 | same | same | 0 |
| B-oracle | 0.437 → 0.767 | 0.754 → 0.778 | 0.670 → 0.863 | 4,205 → 3,264 |

* **RQ2, B against C0:** the accuracy gap closes. pass@1 differences become −0.050 [−0.083, −0.016] (baseline), −0.018 [−0.051, +0.015] (few-shot) and −0.016 [−0.035, +0.003] (thinking). B still costs more per correct: +471 tokens and +2.5 s (baseline), +1,500 and +2.3 s (few-shot), +2,540 and +20.8 s (thinking), all intervals above 0. B's loss of correct stage-1 Python falls from 56/18/29% to 18/13/9%. Silent repair rises a little, to 4.7%, 4.8% and 2.4%.
* **RQ2, B-oracle:** thinking B-oracle (0.863) passes more often than thinking C0 (0.798).
* **RQ3 flips for translation.** Few-shot's gain over baseline for B and B-oracle was headers: it becomes +0.016 [−0.015, +0.049] and +0.011 [−0.015, +0.038]. Thinking now beats few-shot for B (+0.120 [0.085, 0.154]) and B-oracle (+0.085 [0.058, 0.111]), still at a higher cost. C0's comparisons barely move.
* **RQ1:** unchanged (C0 and stage-1 Python barely move).
* **A:** py2many's missing headers also hide passes, but A stays far below C0 (thinking −0.598 [−0.638, −0.560]).

## Tasks py2many can translate: A on the oracle-translatable subset (2026-11-21)

*The numbers in this section predate the file size limit fix; see "Harness error: file size limit" (2026-11-30) below.*

**Question.** How much of A's deficit comes from inputs py2many rejects outright?

**Method.** A task is untranslatable when py2many rejects its reference solution. That is 159 of 512 tasks, the same in all three runs. The other 353 were analyzed with the study's own code: `build_attempts(runs/main/run-{1,2,3}, ..., exclude=<the 159>, header_fix=False/True)` and `performance_table`, giving 3-run means. The script was a scratch script and is not in the repository. Nothing in `runs/` or `results/` changed.

**Why the 159 are rejected** (run 3, py2many's log): comprehensions of any kind, list, set, dict or generator, 119 (py2many 0.9's C++ backend reports all of them as "generator expression elts not implemented"); advanced slicing 33; other 7. Rewriting generator expressions into list comprehensions before py2many was tried on A-oracle: all 51 rewritten inputs were still rejected, and pass@1 was unchanged at 126/512.

**Results on the 353 tasks (pass@1, as scored → with the header fix; tokens per correct with the header fix).**

| Condition | baseline | few-shot | thinking |
| :--- | :--- | :--- | :--- |
| C0 | 0.705 → 0.708 (467) | 0.688 → 0.688 (1,857) | 0.800 → 0.809 (3,712) |
| A | 0.181 → 0.233 (1,197) | 0.199 → 0.250 (4,238) | 0.198 → 0.261 (9,070) |
| B | 0.339 → 0.669 (842) | 0.632 → 0.675 (3,243) | 0.625 → 0.795 (6,063) |
| B-oracle | 0.434 → 0.776 (424) | 0.772 → 0.795 (1,501) | 0.646 → 0.854 (3,088) |
| A-oracle | 0.283 → 0.357 (0) | same | same |

* A gains about 0.05 pass@1 against the full set, but still trails C0 by 0.44–0.55 with the header fix and costs 2.3–2.6× its tokens per correct. To match C0 on tokens per correct at baseline, it would need about 0.60 pass@1.
* No other condition moves by more than 0.024 against the full set, so the subset is not simply easier. It is chosen by A-oracle's own outcome, so it is a best case for py2many.
* py2many still rejects 19% of stage-1 Python on these tasks, against 59% on the excluded tasks.

**The remaining gap is compile errors.** A-oracle, run 3, with the header fix: of the 353 accepted references, 126 pass, 15 fail tests, a sanitizer or a timeout, and 212 fail to compile. The 212 were classified by their compiler log:
* 75: a Python built-in or module name left in the C++ (`list` 20, `set` 14, `sum` 12, `sorted` 11, `map` 11, `math` 10, `None` 9, `str` 6, `ord` 6, …);
* 42: a Python module included as a header (`re.h` 25, `collections.h` 7, `heapq.h` 4, `operator.h` 2, `bisect.h` 2, …);
* 12: a Python method called on a C++ type (no member named …);
* 35: a variable py2many never declares;
* 48: other type and syntax errors.

Unlike the headers, these are gaps in py2many itself. Closing them would mean extending the transpiler, with C++ versions of Python's built-ins and parts of its standard library and comprehension lowering, not correcting the setup.

## Harness error: file size limit (found after the analysis, 2026-11-30)

**Finding.** `configs/experiment.yaml` set `sandbox.max_file_bytes: 16777216`, which `driver.py` applies as `RLIMIT_FSIZE` to every step in the sandbox, `g++` included. With `-g`, the assembly cc1plus writes for a program using `std::regex` is about 26 MB (9 MB without `-g`), so cc1plus was killed (`g++: internal compiler error: File size limit exceeded signal terminated program cc1plus`) and the program was scored as a compile error, whatever its code. It was pointed out to Nicholas from outside. Affected: 353 records in `evals.jsonl` and 358 in `header_check.jsonl` over the three runs (355 found at first, plus 3 whose log was cut, below), on 38 tasks, every one of them a `std::regex` program. A and A-oracle are untouched (py2many includes `re.h` instead, which fails earlier); C0 lost 36 attempts, since Qwen3 writing C++ itself usually writes a character loop, while a translation of Python's `import re` reaches for `std::regex`. With the header fix, these kills were 45% of thinking B-oracle's remaining compile errors and 30% of thinking B's.

**The design's check would have caught it.** Design doc §4.1 has tasks that fail in every condition inspected by hand for harness errors. `results/main/summary.md` listed 15 never-solved MBPP tasks with no known issue, and 8 of them (`mbpp_305`, `396`, `440`, `584`, `607`, `640`, `737`, `756`) are `std::regex` tasks failing only on this. The inspection was not done.

**Check.** The 355 header-check programs found at first, rebuilt from the run records (all sha256 match `tu_sha256`), were compiled in the sandbox image without the limit: all 355 compile (the 3 found later compile too). A 64 MB limit is enough for the one checked by hand. No other sandbox limit kills the compiler: the file size kill is the only `g++` fatal or internal error in any record, and no compile came near the 60 s timeout (none over 30 s).

**Change.** `max_file_bytes` is 268435456 (256 MB). `records.FILE_SIZE_LIMIT` recognises the kill, and, as for the cppitertools error, such a record is never a key's original (`eval_history`), so the re-evaluated key takes the redo's times (Decision 20 otherwise). New: `study evaluate --redo-harness-errors` and `study header-check --redo-harness-errors` evaluate again only the keys whose latest record failed on a known harness error, appending the new records (`redo: true`) to the run's own `evals.jsonl` / `header_check.jsonl`, where they supersede the old ones; nothing is archived and the old records stay in the files. So `study status` now shows 115, 114 and 124 duplicate records for runs 1–3 (353 in all), which is expected; the analysis keeps the latest record per key.

**Header-fix overlay.** The 353 re-evaluated keys no longer fail to compile, but their header-check records remain, and `build_attempts(header_fix=True)` lays any header-check record over the evaluation. Checked 2026-11-30: all 353 have the same outcome in both, and their mean compile time differs by 0.003 s (5.557 s against 5.560 s), so `results/header-fix` is unaffected. Tests: a `std::regex` program passes in the sandbox under the configured limit (it failed at 16 MB), a killed original gives no times, both targeted redos pick only the right keys, and a cut log is still recognised (below). Full suite: 610 passed, 2026-11-30.

**Re-evaluation (2026-11-30).** One worker, nothing else running, 11:58–13:10 EST (`runs/main/redo-fsize.log`). Evaluations: 353 redone, 265 pass, 87 fail a test, 1 stops on a sanitizer error, none fails to compile. Header check: 355 redone, 266 pass, 88 fail a test, 1 sanitizer error. **Three kills were missed at first:** the log keeps only the head of stderr, and for 3 header-check records (`HumanEval_91_is_bored` B baseline run 1, `mbpp_643_text_match_wordz_middle` B thinking run 2, `mbpp_128_long_words` B-oracle thinking run 3) it ends just after `g++: internal compiler error:`. The pattern now also matches that cut form (no other ICE occurs in any record), and the three were checked again: 2 pass, 1 fails a test. In all, 358 header checks were redone (117, 116 and 125 per run): 268 pass, 89 fail a test, 1 sanitizer error. To confirm nothing else is hidden, every remaining compile error whose program uses `std::regex` (118, evaluations and header checks) was compiled under the new limit: only those 3 had compiled; the other 115 fail on real errors. `results/main` and `results/header-fix` are re-analyzed with both, and `report/writeup` is updated throughout. The numbers in the 2026-11-14 header-fix and 2026-11-21 translatable-subset sections above predate this fix.

**Results (combined, 3-run mean, before → after the fix).**

| Condition | baseline pass@1 | few-shot pass@1 | thinking pass@1 | thinking tokens per correct |
| :--- | :--- | :--- | :--- | :--- |
| As scored: C0 | 0.691 → 0.693 | 0.680 → 0.683 | 0.790 → 0.795 | 3,869 → 3,844 |
| As scored: B | 0.344 → 0.361 | 0.624 → 0.628 | 0.615 → 0.631 | 8,090 → 7,890 |
| As scored: B-oracle | 0.437 → 0.477 | 0.754 → 0.798 | 0.670 → 0.711 | 4,205 → 3,962 |
| Header fix: C0 | 0.696 → 0.698 | 0.680 → 0.683 | 0.798 → 0.803 | 3,830 → 3,806 |
| Header fix: B | 0.646 → 0.664 | 0.662 → 0.667 | 0.782 → 0.798 | 6,365 → 6,241 |
| Header fix: B-oracle | 0.767 → 0.809 | 0.778 → 0.822 | 0.863 → 0.904 | 3,264 → 3,116 |

A and A-oracle do not change.

* **RQ2 as scored:** B − C0 narrows to −0.332 [−0.377, −0.288] (baseline), −0.055 [−0.089, −0.018] (few-shot), −0.164 [−0.196, −0.132] (thinking). B − A tokens per correct at baseline is now resolved, −436 [−1,039, −24]. A-oracle − B-oracle seconds per correct at baseline now includes zero, −0.90 [−2.19, +0.18], so A-oracle is cheaper only with thinking.
* **RQ2 with the header fix:** B − C0 is −0.034 [−0.068, −0.001], −0.016 [−0.048, +0.016] and −0.005 [−0.022, +0.011]. Thinking B now all but ties thinking C0 (0.798 against 0.803); it still costs +2,440 tokens and +20.0 s per correct. B-oracle beats C0 in every configuration. Lost in translation: 54/17/27% as scored, 16/12/7% with the header fix.
* **RQ3:** as scored, B's thinking − few-shot moves from −0.008 to +0.003 (still a tie) and B-oracle's stays negative (−0.087 [−0.128, −0.042]). With the header fix, few-shot − baseline for B falls to +0.003 [−0.028, +0.035], and thinking beats few-shot by +0.131 (B) and +0.082 (B-oracle).
* **Translatable subset:** the claim that no condition other than A moves by more than 0.024 no longer holds: few-shot B-oracle moves +0.037 as scored (+0.036 with the header fix). A still trails C0 by 0.44–0.56 with the header fix.
* One unrelated correction in the writeup: few-shot stage-1 Python's pass rate is 0.7435, which rounds to 0.743, not 0.744 as written before.

**Other compile errors (survey, 2026-11-30).** After both fixes and the header fix, 3,563 attempts still fail to compile. Nothing else looks like a harness error:
* **The model-written conditions (B, B-oracle, C0)** have 918, of which 378 are on the 16 harness-defect tasks. The other 540 are a long tail of the model's own mistakes, none above about 20 attempts: `std::get<i>` with a runtime index (21), helpers it calls but never defines (`is_prime`, 22 attempts on 7 tasks), `%` on floats, Python names (`comb`, `split`, `bisect`, `ord`), `string` without `std::`, `unordered_map`/`unordered_set` keyed by a tuple (no hash), C++20 features (`std::numbers`, `bit_width`; every prompt asks for C++17).
* **A MultiPL-E signature trap, not a harness error:** `HumanEval_18_how_many_times` and `mbpp_18_remove_dirty_chars` name a parameter `string`, which hides the type inside the function (13 attempts).
* **Misspelled entry points:** 4 errors fall inside the test program's `main()`, and all 4 are the model "correcting" a misspelled task function name (`cummulative_sum`, `check_occurences`, `all_Bits_Set_In_The_Given_Range`). No signature mismatches.
* **A and A-oracle:** py2many's own gaps, as in the translatable-subset section (Python built-ins and modules such as `re.h`, `collections.h` and `heapq.h` left in the C++).
* **Logs lose the first error when g++ prints a lot:** the driver keeps the last 64 KB of stderr and `cpp._head` then keeps the first 4,000 characters of that, so for long outputs the kept log starts mid-cascade. 150 of the 3,563 logs (4.2%) have no `error:` line (counting A-oracle once per run, as the 3,563 does). Outcomes are unaffected, but `classify-failures` and any survey cannot see the cause for those, and the same cut is what hid the three kills above. Not changed: keeping the head of stderr in the driver instead would fix it, but the runs' records are already written.
