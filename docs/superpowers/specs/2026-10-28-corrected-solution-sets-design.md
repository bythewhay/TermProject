# Corrected Solution Sets and Dataset-Sourced Few-Shot Examples — Design (draft)

Status: approved by Nicholas and built on 2026-10-28 by `docs/superpowers/plans/2026-10-28-corrected-solution-sets.md`. Decisions are marked with who made them: **(Nicholas)** for decisions you made, **(Claude's call)** for defaults you can overrule. Nothing here is built yet. It all lands before the freeze (plan Task 19, Step 5).

## Why

Two published solution sets don't pass the tests the study uses, even though each passes its own benchmark's tests:
* **HumanEval-X's C++ solutions**, used only to validate the C++ harness. 13 of 154 fail validation.
* **The Python reference solutions**, which A-oracle and B-oracle start from. 32 of 474 fail MultiPL-E's typed Python tests (`data/tasks/reference_check.csv`). The tests are fine; the references don't match the version of each task the tests were written for (§3).

Separately, the few-shot C++ examples were written by Claude in an earlier session. They should come from a dataset instead.

## Rule for every corrected set (Nicholas)

* The published set stays as it is and is never overwritten. The corrected set sits beside it, and its filename ends in `_corrected`.
* Every corrected entry carries a note: what changed, why, and who made the change.
* Results are reported for both sets wherever both exist, so a reader can see the effect of the corrections.

## 1. Few-shot C++ examples from HumanEval-X

**Decided (Nicholas):** take the few-shot C++ solutions from HumanEval-X. The write-up states that the examples come only from HumanEval-X and that each one passes MultiPL-E's tests.

**What this implies (from a check on 2026-10-28):**
* HumanEval-X covers HumanEval only, so the two MBPP examples (`mbpp_62_smallest_num`, `mbpp_88_freq_count`) must be replaced by HumanEval tasks. They return to the evaluated set, and two HumanEval tasks leave it, giving 152 HumanEval tasks. With the 38 MBPP tasks that §3 adds, the study has 512 tasks: 152 HumanEval and 360 MBPP.
* An example has to answer MultiPL-E's prompt exactly, so its signature must match the prompt's types. Of the 155 HumanEval tasks:
  * 83 HumanEval-X solutions pass MultiPL-E's harness unchanged, placed before it the way generated code is;
  * 42 of those also have exactly the prompt's types (`std::` and parameter names aside);
  * 35 of those 42 are also outside the pilot sample and have a passing reference. `HumanEval_14_all_prefixes`, the current example, is one of them.
* HumanEval-X uses `int` where MultiPL-E uses `long`, so none of the 35 involves `long`. All of them are string, bool, or float tasks. Most MBPP tasks use `long`, so no example will show it.
* HumanEval-X's solutions start with boilerplate `#include` lines, some unused (`stdio.h`, `stdlib.h`, `math.h`), plus `using namespace std;`. Used verbatim, they may lengthen few-shot outputs, which is a measured cost. `using namespace std;` is harmless to the harness because of the `::NAME` correction.
* Python examples are unchanged in kind: each task's reference solution, prepared like every translator input.
* The few-shot configuration's prompts change, so neither pilot's few-shot numbers carry over to the main run.

**Selection (Claude's call):** keep `HumanEval_14_all_prefixes`, and draw the other two at random (seed 680) from the remaining 34 eligible tasks, so the choice isn't hand-picked. The examples are used verbatim: HumanEval-X's declaration plus its canonical solution, unedited. Eligible means:
* HumanEval-X's solution passes MultiPL-E's corrected harness unchanged;
* its signature has exactly the prompt's types;
* the task's reference passes its Python tests;
* the task isn't a harness-defect task and isn't in the pilot sample.

**Recording the draw (Claude's call):** the builder makes the draw once and records the two task ids here and in `prompts/fewshot/examples.yaml`. The pilot sample and `data/raw/` are both gitignored, so the draw can't be redone from committed files alone. `examples.yaml` holds HumanEval-X's text verbatim and names its source. `study dataset` checks that the text matches HumanEval-X and passes MultiPL-E's harness, the way it already verifies the current examples.

**The draw, made 2026-10-28:**
* Eligible (35): `HumanEval_` 0, 1, 4, 7, 10, 11, 14, 19, 21, 28, 29, 51, 54, 56, 74, 80, 81, 89, 93, 95, 101, 113, 118, 119, 124, 134, 140, 141, 143, 144, 148, 149, 153, 154, 158.
* Procedure: `pool` is the 34 eligible tasks other than `HumanEval_14_all_prefixes`, as full MultiPL-E ids, sorted by HumanEval number; the draw is `random.Random(680).sample(pool, 2)`.
* Result: `HumanEval_153_Strongest_Extension`, then `HumanEval_28_concatenate`. With `HumanEval_14_all_prefixes`, the examples appear in HumanEval-number order: 14, 28, 153.

## 2. HumanEval-X harness validation: published and corrected

**Decided (Nicholas):** keep HumanEval-X's published solutions as the validation set. For tasks where a solution passes HumanEval-X's own tests but not MultiPL-E's, add an adjusted solution that passes MultiPL-E's tests, with a note saying what was adjusted.

**What the check found:** HumanEval-X's solutions pass HumanEval-X's own tests on 154 of 155 tasks. `HumanEval_137_compare_one` needs `boost/any.hpp`, which the sandbox lacks. With the adapter, 141 pass MultiPL-E's harness. The other 13 split as follows:

| Group | Tasks | Corrected? |
| :--- | :--- | :--- |
| No rounding: the prompt asks for 2 decimals, and HumanEval-X's tests allow an error of 0.01 | `HumanEval_71_triangle_area` | yes: round to 2 decimals |
| Different container: HumanEval-X uses `vector` (or `map<char,int>`) where MultiPL-E uses `std::tuple` (or `map<string,long>`), and the adapter cannot convert | `HumanEval_8`, `20`, `87`, `107`, `111`, `112`, `127`, `155` | yes: change the signature's types, plus the body lines that build the result |
| Harness defect: no solution can pass | `HumanEval_92` (contradictory asserts); `103`, `125`, `137` (`Union_…` type) | no: they stay harness-defect tasks |

**Files (Claude's call):**
* `corrections/humaneval_x_corrected.yaml` holds the 9 adjusted solutions. Each entry has `task_id`, `cpp`, and `note`. The note says what changed, why, and that Claude made the change.
* `data/tasks/harness_validation.csv` keeps `humaneval_x_outcome` for the published solution and adds `humaneval_x_corrected_outcome`, blank where there is no corrected entry. Validation covers the 152 evaluated HumanEval tasks; the few-shot examples are checked separately (§1). Expected result: 139 pass with the published solutions and 148 with the corrections. The 4 left are the defect tasks. Today's 141 of 154 counts the two tasks that will become few-shot examples, both of which pass.

## 3. Python reference solutions: published and corrected

**Decided (Nicholas):** the runs use the corrected references. The write-up says what was done to correct each one. A-oracle and B-oracle, and the few-shot Python examples, start from the corrected reference wherever one exists. The published reference's result stays recorded in the reference check, so the "both sets" rule above is met there and not by running the oracles twice.

**Why the 32 fail (check on 2026-10-28).** Every one of the 32 test programs can be passed: each corrected reference below passes MultiPL-E's typed Python tests. The failures come from three causes:
1. **MBPP was revised, and the reference came from the old version (18 tasks).** `load_tasks` takes MBPP code from the original release (`data/raw/mbpp/full.jsonl`). MultiPL-E built its tests from MBPP's later "sanitized" release, in which MBPP's authors rewrote some task statements and tests. The sanitized release has its own solution for each task, and all 18 pass unchanged.
   * return a bool, not a message (8): `mbpp_16`, `285`, `406`, `433`, `434`, `454`, `643`, `756`. In `756` the task itself changed, from "zero or one b" to "one or more b's".
   * return the value, not its `str()` (4): `mbpp_75`, `117`, `438`, `757`.
   * return a different value (3): `mbpp_130` (the item, not the item and its count), `436` (all negatives, not the first one), `452` (0, not `None`).
   * input handling (3): `mbpp_92` takes a number, not a string; `172` reads past the end of the string, which the new tests `'stds'` and `''` reach; `631` returns before swapping underscores back to spaces, which the new test `'The_Avengers'` reaches.
2. **MultiPL-E retyped the tests (13 tasks).** To get tests that translate to C++, MultiPL-E gave each function a typed signature and rewrote the expected values to match. The sanitized solutions still fail these:
   * the signature says `List`, the tests now expect lists, and the code returns tuples (10): `mbpp_255`, `257`, `259`, `310`, `401`, `417`, `444` (a `str()` of tuples), `445`, `560`, `783`.
   * the signature says `bool`, the tests now say `== True`, and the code returns a regex match object (3): `mbpp_737`, `787`, `794`.
3. **MultiPL-E made a HumanEval input a float (1 task).** `HumanEval_151_double_the_difference` takes `List[float]`, and MultiPL-E rewrote the test inputs as floats (`[5, 4]` became `[5.0, 4.0]`). The canonical solution decides "is an integer" by looking for a `.` in `str(i)`, so every float is skipped and it returns 0 instead of 25.

**Decided (Nicholas, 2026-10-28):** every MBPP reference comes from MBPP sanitized, the release MultiPL-E's tests were built from. This replaces the original release (`full.jsonl`) in `load_tasks` for all MBPP tasks. It is a change of source, not a correction. The published reference set is then HumanEval's canonical solutions plus MBPP sanitized's solutions, and the corrected set holds only the hand edits.

What the switch does to the references (checked on the host on 2026-10-28):
* The 18 cause-1 tasks pass.
* 276 of the 289 MBPP references that already passed have identical code in both releases. The other 13 change and still pass. Two of them, `mbpp_478_remove_lowercase` and `mbpp_628_replace_spaces`, are in the pilot sample, so their pilot oracle results don't carry over.
* 14 references still fail: the 13 cause-2 tasks and `HumanEval_151`. These make up the corrected set.

**Corrections (Claude's call):** one hand edit each, the smallest one that makes the reference pass.
* Cause 2: one edit to the return line of MBPP sanitized's solution. The edit converts the tuples to lists, or wraps the match in `bool(...)` (13). `560` returns `sorted(...)` of its set, because a set has no order and the tests expect ascending order.
* Cause 3: the canonical solution's check `"." not in str(i)` replaced by `i == int(i)` (1).

The edits, as checked. Each MBPP edit applies to MBPP sanitized's raw code, before the prompt's type annotations are merged in, which is the text these strings match. The `HumanEval_151` edit applies to the reference, which is the prompt plus the canonical solution.

| Task | Replace | With |
| :--- | :--- | :--- |
| `mbpp_255_combinations_colors` | `return list(combinations_with_replacement(l,n))` | `return [list(c) for c in combinations_with_replacement(l,n)]` |
| `mbpp_257_swap_numbers` | `return (a,b)` | `return [a,b]` |
| `mbpp_259_maximize_elements` | `return (res)` | `return [list(t) for t in res]` |
| `mbpp_310_string_to_tuple` | `return result` | `return list(result)` |
| `mbpp_401_add_nested_tuples` | `return (res)` | `return [list(t) for t in res]` |
| `mbpp_417_group_tuples` | `[tuple(values) for` | `[list(values) for` |
| `mbpp_444_trim_tuple` | `return (str(res))` | `return [list(t) for t in res]` |
| `mbpp_445_index_multiplication` | `return (res)` | `return [list(t) for t in res]` |
| `mbpp_560_union_elements` | `return (res)` | `return sorted(res)` |
| `mbpp_783_rgb_to_hsv` | `return h, s, v` | `return [h, s, v]` |
| `mbpp_737_check_str` | `return re.search(regex, string)` | `return bool(re.search(regex, string))` |
| `mbpp_787_text_match_three` | `return re.search(patterns,  text)` (two spaces) | `return bool(re.search(patterns,  text))` |
| `mbpp_794_text_starta_endb` | `return re.search(patterns,  text)` (two spaces) | `return bool(re.search(patterns,  text))` |
| `HumanEval_151_double_the_difference` | `"." not in str(i)` | `i == int(i)` |

Each "Replace" string occurs exactly once in its source. All 14 were checked to pass on the host's Python. `study dataset` verifies them again in the sandbox.

**Files (Claude's call):**
* `corrections/references_corrected.yaml` lists the 14. Each entry has:
  * the task id;
  * the edit, as the text replaced and its replacement;
  * a note saying what changed, why, and that Claude made the change.
* The HumanEval-X corrected file (§2) goes in the same folder, so both corrected sets sit together. `corrections/` joins the frozen paths.
* `data/tasks/tasks.jsonl` keeps `reference_python` as published (now MBPP sanitized for MBPP tasks). It adds `reference_python_corrected`, which is empty where there is no correction.
* `data/tasks/reference_check.csv` keeps `reference_outcome` and adds `reference_corrected_outcome`. Expected: 14 failures with the published references, none with the corrections.

**What changes:**
* A-oracle and B-oracle can now succeed on the 32 tasks. Design doc §4.1 ("their attempts count as failures"), §6.2, and `report/notes.md` change to match. The never-solved table stops marking these tasks.
* Five pilot tasks get a different oracle input, so their pilot oracle results don't carry over: three of the 32 (`mbpp_406`, `631`, `783`) and the two changed references above.
* The write-up states where the oracle inputs come from: HumanEval's canonical solutions, MBPP sanitized, and 14 hand edits.

**Selection changes with the switch.** Criterion (d) keeps a task only if its reference has the signature the harness calls. It currently excludes 40 MBPP tasks. In 16 of them, MultiPL-E renamed the function. In the other 24, MultiPL-E dropped a parameter, mostly a C-style length argument such as `kth_element(arr, n, k)`. MBPP sanitized made the same changes, because MultiPL-E built its signatures from it. With the sanitized references:
* only 2 tasks still fail (d): `mbpp_56_checks` and `mbpp_627_find_First_Missing`;
* 38 tasks become eligible, and all 38 references pass their typed Python tests;
* none of the 38 uses a `Union_` type;
* their C++ harnesses have not been through `study check-harness` yet;
* none is in the pilot sample, which was drawn from the 474.

**Decided (Nicholas, 2026-10-28):** the 38 join the study. As a result:
* the task set becomes **512**: 152 HumanEval and 360 MBPP, up 8% from 474;
* a run takes about 14.5 GPU-hours instead of 13.4, so 3 runs take about 43 GPU-hours and about 53 h of wall time, instead of 49 h;
* the counts change wherever they appear: the design doc (§4.1, §4.10, §7, §8, §11, §13) and the README. The proposal's counts change too, but the proposal is Nicholas's to edit;
* `study check-harness` runs on all 512. A new task whose harness turns out to be defective stays in the study and is marked like the existing 16;
* the pilot sample stays as drawn: 60 tasks from the 474, seed 680, recorded in `runs/pilot-01/sample.json`. The pilot is finished. Re-running `study pilot` on 512 tasks would draw a different sample, so it must not be re-run.

## Write-up changes once built

Beyond the count sections above, these need updating:
* design doc §4.3 and §13 "Few-shot examples": the examples come from HumanEval-X, chosen by a seeded draw;
* design doc §4.1: the reference source, the 14 corrections, criterion (d) excluding 2 tasks instead of 40, and HumanEval_71 is now diagnosed;
* design doc §6.2: oracle input now passes its tests for every task;
* design doc §10: HumanEval-X now also supplies the few-shot examples, not only harness validation;
* `report/notes.md`: the reference-check entry, plus a new entry on the MBPP release switch and its effect on selection;
* the proposal's references gain a HumanEval-X citation. This is Nicholas's edit.
