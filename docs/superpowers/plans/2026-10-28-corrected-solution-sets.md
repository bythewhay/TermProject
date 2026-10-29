# Corrected Solution Sets Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rebuild the study's task set with MBPP sanitized references, two `_corrected` solution sets, and HumanEval-X few-shot examples, giving 512 tasks, before plan Task 19 Step 5 of `2026-10-22-main-run.md`.

**Architecture:** `load_tasks` takes MBPP code from `sanitized.jsonl` and applies the reference edits listed in `corrections/references_corrected.yaml`. Each task carries the published reference and, where it exists, a corrected one; the runs read `Task.run_reference`. `study check-harness` also evaluates the corrected HumanEval-X solutions from `corrections/humaneval_x_corrected.yaml`. `study dataset` verifies the few-shot examples against HumanEval-X's text.

**Tech Stack:** Python 3.12+, PyYAML, pytest (the `sandbox` marker needs Docker and `transpile-study-sandbox:latest`), the existing `study` CLI.

**Spec:** `docs/superpowers/specs/2026-10-28-corrected-solution-sets-design.md`

## Global Constraints

- A published set is never overwritten. A corrected set sits beside it, and its filename ends in `_corrected`.
- Every corrected entry carries a note that says what changed, why, and who made the change.
- Every MBPP reference comes from MBPP sanitized (`data/raw/mbpp/sanitized.jsonl`). This is a change of source, not a correction.
- A-oracle, B-oracle and the few-shot Python examples start from the corrected reference wherever one exists.
- The few-shot C++ examples are HumanEval-X's `declaration` plus `canonical_solution`, unedited: `HumanEval_14_all_prefixes`, plus 2 tasks drawn at random with seed 680.
- The study has 512 tasks: 152 HumanEval and 360 MBPP.
- Defective tasks stay in the study and are marked. They are never excluded.
- Layout: code used only by `study dataset` and `study check-harness` goes in `dataset/components/`. Features never import another feature's `components/`, and `shared/` never imports a feature.
- Don't re-run `study pilot`. The pilot is finished, and on 512 tasks it would draw a different sample.
- `pilot/run.py` keeps reading `reference_python` and is not changed.
- The proposal is Nicholas's to edit. No task touches `proposal/`.

## Review Focus

1. An edit whose "replace" text matches zero times, or more than once, in a re-fetched source. Expected: `load_tasks` raises an error naming the task. The test is in Task 1.
2. A corrected entry that names a task that is excluded, misspelled, or not a HumanEval task. Expected: `study dataset` or `study check-harness` stops and names the entry. The test is in Task 3, and Task 4 reuses the same helper.
3. A corrected reference that fails its tests. Expected: `study dataset` stops before writing anything, and does not record a failure. The test is in Task 3.
4. A few-shot example whose C++ has drifted from HumanEval-X, for example by a hand edit or reformatting. Expected: `study dataset` stops and names the task. Only leading and trailing whitespace is ignored. The test is in Task 5.
5. A corrected entry with no note, an empty note, or a duplicate task id. Expected: the loader stops and names the entry. The tests are in Tasks 2 and 4.

---

### Task 1: MBPP references from sanitized, and a corrected reference per task

**Files:**
- Modify: `src/transpile_study/shared/tasks.py` (module docstring, `Task`, `load_tasks`)
- Test: `tests/test_tasks.py`

**Interfaces:**
- Produces:
  ```python
  # shared/tasks.py
  @dataclass(frozen=True)
  class Task:
      ...existing fields...
      reference_python_corrected: str | None = None   # last field; None where no correction exists

      @property
      def run_reference(self) -> str | None:   # reference_python_corrected if not None, else reference_python

  def load_tasks(raw_dir: str | Path = "data/raw",
                 reference_edits: Mapping[str, tuple[str, str]] | None = None) -> list[Task]
      # reference_edits: task_id -> (text replaced, replacement)
  ```

- [ ] **Step 1: Write the failing tests** in `tests/test_tasks.py`. The tests that use fetched data take the existing `skipif` on `RAW / "multipl-e"`.
  - `test_load_tasks_on_fetched_data`:
    - keep the existing asserts, including mbpp_62's `return min(xs)`;
    - add `sum(t.source == "mbpp" and t.reference_python is None for t in tasks) == 2`;
    - add that `"def kth_element(arr: List[int], k: int) -> int:"` is in `by_id["mbpp_101_kth_element"].reference_python`;
    - add `all(t.reference_python_corrected is None for t in tasks)`.
  - `test_load_tasks_applies_an_mbpp_edit_to_the_raw_sanitized_code`: call it with `{"mbpp_257_swap_numbers": ("return (a,b)", "return [a,b]")}`. That task's `reference_python` contains `"return (a, b)"`, and its `reference_python_corrected` contains `"return [a, b]"` and `"def swap_numbers(a: int, b: int) -> List[int]:"`. Every other task's `reference_python_corrected` is None.
  - `test_load_tasks_applies_a_humaneval_edit_to_the_canonical_solution`: call it with `{"HumanEval_151_double_the_difference": ('"." not in str(i)', "i == int(i)")}`. The corrected reference contains `i == int(i)`, and the published one still contains `"." not in str(i)`.
  - `test_load_tasks_rejects_an_edit_that_does_not_match_exactly_once`: two cases, each expecting `pytest.raises(ValueError, match="mbpp_257_swap_numbers")`:
    - `("no such text", "x")`;
    - `("a", "b")`, whose text occurs several times.
  - `test_load_tasks_rejects_an_edit_for_an_unknown_task`: `{"mbpp_9999_nope": ("a", "b")}` raises `ValueError` matching `mbpp_9999_nope`.
  - `test_run_reference_prefers_the_corrected_reference`. This test needs no data. Build a `Task` with `reference_python="p"`:
    - `run_reference == "p"` when nothing is corrected;
    - `run_reference == "c"` with `reference_python_corrected="c"`.

- [ ] **Step 2: Run the tests and check they fail.** Run `.venv/bin/pytest tests/test_tasks.py -q`. Expected: the new tests FAIL. `kth_element` fails because its reference is None today, and the others fail on `TypeError: unexpected keyword argument`.

- [ ] **Step 3: Implement it in `shared/tasks.py`:**
  - read `raw / "mbpp" / "sanitized.jsonl"` instead of `full.jsonl`;
  - apply each edit to the source text before the reference is built: the raw sanitized `code` for MBPP, the canonical `solution` body for HumanEval;
  - build `reference_python_corrected` exactly as `reference_python` is built, using `merge_annotations` for MBPP and the prompt plus the solution for HumanEval;
  - raise `ValueError` naming the task when the replaced text doesn't occur exactly once, and for edit task ids that aren't among the loaded tasks;
  - update the module docstring: references come from MBPP sanitized, and criterion (b) is recorded, not applied.

- [ ] **Step 4: Run the tests and check they pass.** Run `.venv/bin/pytest tests/test_tasks.py tests/test_select.py tests/test_orchestrate.py -q`. Expected: PASS.

- [ ] **Step 5: Commit.**
  ```bash
  git add src/transpile_study/shared/tasks.py tests/test_tasks.py
  git commit -m "References come from MBPP sanitized; tasks carry a corrected reference where one exists"
  ```

### Task 2: The corrected-references file and its loader

**Files:**
- Create: `corrections/references_corrected.yaml`
- Create: `src/transpile_study/dataset/components/corrected_sets.py`
- Modify: `src/transpile_study/dataset/components/corrections.py` (`correct_task`, `Correction.field` comment)
- Modify: `src/transpile_study/shared/git.py` (`FROZEN_PATHS`)
- Modify: `configs/experiment.yaml` (`dataset:` block)
- Test: `tests/test_corrected_sets.py` (new), `tests/test_corrections.py`, `tests/test_git.py`

**Interfaces:**
- Consumes: `load_tasks(raw_dir, reference_edits)` and `Task.reference_python_corrected` from Task 1.
- Produces:
  ```python
  # dataset/components/corrected_sets.py
  def load_reference_edits(path: Path) -> dict[str, tuple[str, str]]
      # task_id -> (replace, with); SystemExit naming the entry when task_id, replace, with or note is
      # missing or empty, or when a task_id repeats
  ```
  - `configs/experiment.yaml` `dataset:` gains `reference_corrections: corrections/references_corrected.yaml` and `humaneval_x_corrections: corrections/humaneval_x_corrected.yaml`.
  - `FROZEN_PATHS == ("src", "configs", "prompts", "docker", "harness", "corrections", "data/tasks", "pyproject.toml")`

- [ ] **Step 1: Write the failing tests.**
  - `tests/test_corrected_sets.py::test_load_reference_edits_reads_replace_and_with`: a tmp YAML with one entry gives `{"t": ("old", "new")}`.
  - `test_load_reference_edits_rejects_an_entry_without_a_note`: two cases, a missing note and `note: ""`. Each raises `SystemExit` whose message names the task id.
  - `test_load_reference_edits_rejects_a_repeated_task`: raises `SystemExit` naming the task id.
  - `test_the_committed_file_lists_the_spec_corrections` checks that `load_reference_edits(Path("corrections/references_corrected.yaml"))` has exactly these keys:
    - `mbpp_255_combinations_colors`, `mbpp_257_swap_numbers`, `mbpp_259_maximize_elements`;
    - `mbpp_310_string_to_tuple`, `mbpp_401_add_nested_tuples`, `mbpp_417_group_tuples`;
    - `mbpp_444_trim_tuple`, `mbpp_445_index_multiplication`, `mbpp_560_union_elements`;
    - `mbpp_783_rgb_to_hsv`, `mbpp_737_check_str`, `mbpp_787_text_match_three`;
    - `mbpp_794_text_starta_endb`, `HumanEval_151_double_the_difference`.
  - `@pytest.mark.sandbox test_every_corrected_reference_passes_its_tests(sandbox, cfg)` uses the fetched-data `skipif`. It calls `load_tasks(RAW, load_reference_edits(...))` and then `correct_task`. For every task with a corrected reference, `run_python_tests(sandbox, cfg, t.reference_python_corrected, t.python_tests).passed` is true, and `run_python_tests(sandbox, cfg, t.reference_python, t.python_tests).passed` is false, so the correction was needed.
  - `tests/test_corrections.py`:
    - `test_corrections_on_fetched_data` now expects `(typing_fields["python_prompt"], typing_fields["reference_python"]) == (36, 36)`, because one more reference merges with sanitized. The other counts stay: `(123, 16, 558)`, 133 and 33.
    - add `test_typing_imports_also_fix_the_corrected_reference`: a task with the same missing `Union` import in `reference_python_corrected` gets the same fix, recorded with `field="reference_python_corrected"`.
  - `tests/test_git.py::test_frozen_paths_are_what_can_change_results` expects the new tuple. Add `"corrections/references_corrected.yaml"` to the parametrized list in `test_edits_in_a_frozen_path_block_a_main_run`.

- [ ] **Step 2: Run the tests and check they fail.** Run `.venv/bin/pytest tests/test_corrected_sets.py tests/test_corrections.py tests/test_git.py -q`. Expected: FAIL, with `corrected_sets` not found and the tuple mismatched.

- [ ] **Step 3: Write `corrections/references_corrected.yaml`** with a header comment that states the rule (the published set is never overwritten, every entry has a note) and points to spec §3. Each entry has `task_id`, `replace`, `with` and `note`. The 14 `replace`/`with` pairs are the spec's §3 table, character for character, including the two spaces in `787` and `794`. Use YAML block or quoted scalars so the quotes in `"." not in str(i)` survive. Each note says three things:
  - what changed;
  - why, naming the cause: for cause 2, "MultiPL-E's typed tests expect a list" or "…expect `True`/`False`"; for `HumanEval_151`, "MultiPL-E made the inputs floats";
  - `Claude, 2026-10-28`.

- [ ] **Step 4: Implement `load_reference_edits`, the `correct_task` change, `FROZEN_PATHS` and the two config keys.**
  - `correct_task` runs `_add_typing_imports` on `reference_python_corrected` when it isn't None.

- [ ] **Step 5: Run the tests and check they pass.** Run `.venv/bin/pytest tests/test_corrected_sets.py tests/test_corrections.py tests/test_git.py tests/test_layout.py -q`, then `.venv/bin/pytest -m sandbox tests/test_corrected_sets.py -q`. Expected: PASS.

- [ ] **Step 6: Commit.**
  ```bash
  git add corrections/references_corrected.yaml src/transpile_study/dataset/components/corrected_sets.py \
    src/transpile_study/dataset/components/corrections.py src/transpile_study/shared/git.py configs/experiment.yaml \
    tests/test_corrected_sets.py tests/test_corrections.py tests/test_git.py
  git commit -m "Corrected references: 14 noted edits in corrections/, which joins the freeze"
  ```

### Task 3: `study dataset` records both reference outcomes, and the runs use the corrected reference

**Files:**
- Modify: `src/transpile_study/dataset/select.py` (`build_dataset`, `_write_reference_check`)
- Modify: `src/transpile_study/run/orchestrate.py:122`
- Modify: `src/transpile_study/dataset/components/few_shot.py` (both reads of `task.reference_python`)
- Modify: `src/transpile_study/analysis/components/tables.py` (`task_issues`, the reference part)
- Test: `tests/test_select.py`, `tests/test_orchestrate.py`, `tests/test_bootstrap.py`

**Interfaces:**
- Consumes: `load_reference_edits` (Task 2), `load_tasks(raw_dir, reference_edits)`, `Task.run_reference` (Task 1).
- Produces:
  ```python
  # dataset/components/corrected_sets.py
  def entries_outside(entries: Iterable[str], tasks: Iterable[Task]) -> list[str]
      # the entry task ids that name none of `tasks`, sorted; Task 4 reuses it for HumanEval-X
  # dataset/select.py
  def check_corrected(candidates: list[Task], check, workers: int, stop: StopFlag | None = None) -> None
      # runs `check` on every candidate's reference_python_corrected; SystemExit naming each failing
      # or unchecked task, so nothing is written
  ```
  - `reference_check.csv` columns: `task_id, reference_outcome, reason, reference_corrected_outcome`. The last column is `pass`, or blank where there is no correction.
  - `summary.json` gains `"reference_corrected": <int>`, the number of corrected references. `"reference_fails"` stays the number of published failures.
  - `_write_reference_check(tasks: list[Task], failed: dict[str, str], path: Path) -> None` writes `pass` in the new column for tasks with `reference_python_corrected`.

- [ ] **Step 1: Write the failing tests.**
  - `tests/test_select.py::test_reference_check_records_the_corrected_outcome(tmp_path)`. Pass three tasks: one plain; one failing, with `reference_python_corrected="c"`; one failing, with none. The rows read back as:
    - `("a", "pass", "", "")`;
    - `("b", "fail", "<reason>", "pass")`;
    - `("c", "fail", "<reason>", "")`.
  - `test_check_corrected_exits_naming_a_failing_corrected_reference`: uses a fake `check`, like `test_reference_failures_exits_when_a_check_raises`. Of two candidates with a corrected reference, one fails, and `SystemExit` names it. A candidate without a corrected reference is not checked.
  - `tests/test_corrected_sets.py::test_entries_outside_names_an_entry_for_an_excluded_task`: `entries_outside(["a", "zz"], [task("a"), task("b")]) == ["zz"]`.
  - `tests/test_orchestrate.py::test_the_oracles_start_from_the_corrected_reference(fake_executor)`. Run `execute_and_log(tasks=[replace(task("t1"), reference_python_corrected=CORRECTED)], configs=["baseline"])`. Then `sorted(fake_executor.annotated) == sorted([S1_CODE, CORRECTED])`.
  - `tests/test_bootstrap.py`: extend `test_task_issues_combine_the_harness_check_and_the_reference_check` with a fourth reference row, `["fixed", "fail", "…", "pass"]`, whose issue is `""`. Add a header without the new column (old CSVs) and check it still reads.

- [ ] **Step 2: Run the tests and check they fail.** Run `.venv/bin/pytest tests/test_select.py tests/test_orchestrate.py tests/test_bootstrap.py -q`. Expected: the new tests FAIL.

- [ ] **Step 3: Implement it.**
  - `build_dataset` calls `load_tasks(ds["raw_dir"], load_reference_edits(Path(ds["reference_corrections"])))`.
  - Before any sandbox work, it exits if `entries_outside(edits, candidates)` is non-empty. `load_tasks` already rejects unknown ids, and this also catches an edit for an excluded task.
  - After `reference_failures`, it runs `check_corrected` on the candidates that have a corrected reference.
  - It adds `"reference_corrected"` to the summary.
  - `orchestrate.py:122` and `few_shot.py` read `task.run_reference`.
  - `task_issues` adds "reference fails its Python tests" only when `reference_outcome != "pass"` and `r.get("reference_corrected_outcome", "") != "pass"`.
  - Replace the comment above `failed = reference_failures(...)` with: "published references are recorded, not applied; the runs use the corrected reference where one exists (spec §3)".

- [ ] **Step 4: Run the tests and check they pass.** Run `.venv/bin/pytest -q -m "not sandbox"`. Expected: PASS. `test_build_dataset_on_fetched_data` is a sandbox test, and Task 6 updates it.

- [ ] **Step 5: Commit.**
  ```bash
  git add src/transpile_study/dataset/select.py src/transpile_study/run/orchestrate.py \
    src/transpile_study/dataset/components/few_shot.py src/transpile_study/dataset/components/corrected_sets.py \
    src/transpile_study/analysis/components/tables.py \
    tests/test_select.py tests/test_orchestrate.py tests/test_bootstrap.py tests/test_corrected_sets.py
  git commit -m "study dataset checks published and corrected references; the oracles start from the corrected one"
  ```

### Task 4: Corrected HumanEval-X solutions in `study check-harness`

**Files:**
- Create: `src/transpile_study/dataset/components/humaneval_x.py`
- Create: `corrections/humaneval_x_corrected.yaml`
- Modify: `src/transpile_study/dataset/harness_check.py` (move its HumanEval-X helpers out; `COLUMNS`, `_check`, `check_harness`)
- Modify: `src/transpile_study/dataset/components/corrected_sets.py`
- Modify: `src/transpile_study/analysis/components/tables.py` (`task_issues`, the HumanEval-X part)
- Test: `tests/test_harness_check.py`, `tests/test_corrected_sets.py`, `tests/test_bootstrap.py`

**Interfaces:**
- Consumes: `configs/experiment.yaml` `dataset.humaneval_x_corrections` (Task 2); `entries_outside` (Task 3).
- Produces:
  ```python
  # dataset/components/humaneval_x.py   (moved from harness_check.py, behaviour unchanged unless noted)
  def load_humaneval_x(raw_dir: str | Path) -> list[dict]          # rows of humaneval-x/cpp.jsonl
  def humaneval_x_row(task: Task, rows: list[dict]) -> dict
  def humaneval_x_solution(row: dict) -> str
  def humaneval_x_name(row: dict) -> str
  def humaneval_x_tu(task: Task, row: dict, solution: str | None = None) -> str   # new: solution defaults to the published one

  # dataset/components/corrected_sets.py
  def load_humaneval_x_corrected(path: Path) -> dict[str, str]
      # task_id -> cpp; SystemExit naming the entry when task_id, cpp or note is missing or empty, or a task_id repeats
  ```
  - `COLUMNS` gains `humaneval_x_corrected_outcome` after `humaneval_x_detail`. It holds the outcome, or blank where there is no corrected entry.

- [ ] **Step 1: Write the failing tests.**
  - `tests/test_harness_check.py`: import the helpers from `dataset.components.humaneval_x`.
  - `test_the_committed_file_lists_nine_corrections`: the keys of `load_humaneval_x_corrected(Path("corrections/humaneval_x_corrected.yaml"))` are:
    - `HumanEval_8_sum_product`, `HumanEval_20_find_closest_elements`, `HumanEval_71_triangle_area`;
    - `HumanEval_87_get_row`, `HumanEval_107_even_odd_palindrome`, `HumanEval_111_histogram`;
    - `HumanEval_112_reverse_delete`, `HumanEval_127_intersection`, `HumanEval_155_even_odd_count`.

    Each entry's function name, `cpp_function_name` of the line that defines it, equals `humaneval_x_name` of its published row.
  - `@pytest.mark.sandbox @needs_data @pytest.mark.parametrize("task_id", <the nine>) test_corrected_humaneval_x_solution_passes_where_the_published_one_fails(sandbox, cfg, task_id)`:
    - `evaluate_cpp(sandbox, cfg, humaneval_x_tu(task, row)).outcome != "pass"`;
    - `evaluate_cpp(sandbox, cfg, humaneval_x_tu(task, row, corrected[task_id])).outcome == "pass"`.

    `task` comes from the corrected, kept tasks, as in the existing `corrected_kept()`.
  - `tests/test_corrected_sets.py::test_load_humaneval_x_corrected_rejects_an_entry_without_a_note`: missing and empty notes each raise `SystemExit` naming the task.
  - `tests/test_bootstrap.py`: a harness row `["fixed", "pass", "", "", "compile_error", "adapter:…", "pass"]` has issue `""`. The existing rows gain an empty seventh column. A header without the new column still reads.

- [ ] **Step 2: Run the tests and check they fail.** Run `.venv/bin/pytest tests/test_harness_check.py tests/test_corrected_sets.py tests/test_bootstrap.py -q`. Expected: FAIL on the import and the missing file.

- [ ] **Step 3: Write `corrections/humaneval_x_corrected.yaml`.** Each entry has `task_id`, `cpp` (the whole solution: HumanEval-X's declaration plus canonical solution, with only the lines below changed) and `note` (what changed, why, `Claude, 2026-10-28`).
  - `HumanEval_71`: `return area;` becomes `return round(area * 100) / 100;`.
  - The 8 container tasks: change each container to the one MultiPL-E's signature uses (a `std::tuple` for a `vector`; `std::string` keys for `char` keys in `HumanEval_111`), and change only the lines that build or read those values. Scalar element types (`int`) stay, because the adapter converts them. The target signatures are:
    - `std::tuple<long, long> sum_product(std::vector<long> numbers)`
    - `std::tuple<float, float> find_closest_elements(std::vector<float> numbers)`
    - `std::vector<std::tuple<long, long>> get_row(std::vector<std::vector<long>> lst, long x)`
    - `std::tuple<long, long> even_odd_palindrome(long n)`
    - `std::map<std::string,long> histogram(std::string test)`
    - `std::tuple<std::string, bool> reverse_delete(std::string s, std::string c)`
    - `std::string intersection(std::tuple<long, long> interval1, std::tuple<long, long> interval2)`
    - `std::tuple<long, long> even_odd_count(long num)`

- [ ] **Step 4: Implement it.**
  - Move the helpers into `humaneval_x.py`, with `load_humaneval_x` replacing the inline read in `check_harness`.
  - `check_harness` loads `load_humaneval_x_corrected(Path(ds["humaneval_x_corrections"]))`. Before any sandbox work, it exits naming `entries_outside(corrected, [t for t in tasks if t.source == "humaneval"])` when that list is non-empty.
  - `_check` evaluates the corrected entry, when there is one, with `humaneval_x_tu(task, row, cpp)`. An `AdapterError` is recorded as `compile_error`.
  - The final print adds `, {n_pass} of {n_corrected} corrected HumanEval-X solutions pass`.
  - `task_issues` adds "HumanEval-X solution rejected" only when `humaneval_x_outcome not in ("", "pass")` and `r.get("humaneval_x_corrected_outcome", "") != "pass"`.

- [ ] **Step 5: Run the tests and check they pass.** Run `.venv/bin/pytest tests/test_harness_check.py tests/test_corrected_sets.py tests/test_bootstrap.py tests/test_layout.py -q`, then `.venv/bin/pytest -m sandbox tests/test_harness_check.py -q`. Expected: PASS.

- [ ] **Step 6: Commit.**
  ```bash
  git add corrections/humaneval_x_corrected.yaml src/transpile_study/dataset/components/humaneval_x.py \
    src/transpile_study/dataset/components/corrected_sets.py src/transpile_study/dataset/harness_check.py \
    src/transpile_study/analysis/components/tables.py tests/test_harness_check.py tests/test_corrected_sets.py tests/test_bootstrap.py
  git commit -m "check-harness validates 9 corrected HumanEval-X solutions beside the published ones"
  ```

### Task 5: Few-shot examples from HumanEval-X

**Files:**
- Modify: `prompts/fewshot/examples.yaml`
- Modify: `src/transpile_study/dataset/components/few_shot.py` (`build_few_shot`)
- Modify: `src/transpile_study/dataset/select.py` (passes the HumanEval-X rows)
- Modify: `src/transpile_study/shared/tasks.py` (the comment on `FewShotExample.cpp`)
- Modify: `docs/superpowers/specs/2026-10-28-corrected-solution-sets-design.md` (§1, record the draw)
- Test: `tests/test_prompts.py` or a new `tests/test_few_shot.py`

**Interfaces:**
- Consumes: `load_humaneval_x`, `humaneval_x_row` and `humaneval_x_solution` (Task 4); `Task.run_reference` (Task 1).
- Produces:
  ```python
  def build_few_shot(sandbox: Sandbox, cfg: dict, spec_path: Path, tasks: dict[str, Task],
                     hx_rows: list[dict]) -> list[FewShotExample]
      # before any sandbox work: SystemExit naming the task when it isn't a HumanEval task, or when
      # spec["cpp"].strip() != humaneval_x_solution(humaneval_x_row(task, hx_rows)).strip()
  ```

- [ ] **Step 1: Reproduce the draw.** Run the draw with this procedure:
  - `pool` is the 34 eligible tasks below, without `HumanEval_14_all_prefixes`, sorted by HumanEval number;
  - draw `random.Random(680).sample(pool, 2)`.

  The 35 eligible tasks are `HumanEval_` 0, 1, 4, 7, 10, 11, 14, 19, 21, 28, 29, 51, 54, 56, 74, 80, 81, 89, 93, 95, 101, 113, 118, 119, 124, 134, 140, 141, 143, 144, 148, 149, 153, 154, 158. Use the full MultiPL-E ids from `data/tasks/tasks.jsonl`.

  Expected: `['HumanEval_153_Strongest_Extension', 'HumanEval_28_concatenate']`.

  Record the list, the seed, the procedure and the result in spec §1, under "Recording the draw".

- [ ] **Step 2: Write the failing tests.**
  - `test_few_shot_examples_are_the_drawn_humaneval_x_tasks`: the task ids in `prompts/fewshot/examples.yaml` are `["HumanEval_14_all_prefixes", "HumanEval_28_concatenate", "HumanEval_153_Strongest_Extension"]`, ordered by HumanEval number.
  - `test_few_shot_examples_are_humaneval_x_verbatim`: needs fetched data. For each entry, `entry["cpp"].strip() == humaneval_x_solution(row).strip()`.
  - `test_build_few_shot_rejects_an_edited_example(tmp_path)`: a spec whose `cpp` differs from a synthetic HumanEval-X row by one character. `build_few_shot(None, {}, spec, {id: task}, rows)` raises `SystemExit` naming the task, before it touches the sandbox, which is `None`.
  - `test_build_few_shot_rejects_an_mbpp_example(tmp_path)`: same shape, with `source="mbpp"`.

- [ ] **Step 3: Run the tests and check they fail.** Run `.venv/bin/pytest tests/test_few_shot.py -q`. Expected: FAIL.

- [ ] **Step 4: Rewrite `prompts/fewshot/examples.yaml`.**
  - Header comment: the examples come only from HumanEval-X (`data/raw/humaneval-x/cpp.jsonl`), as the declaration plus the canonical solution, unedited. Each passes MultiPL-E's corrected harness. They were chosen by the draw in Step 1 (seed 680) under the eligibility rule in spec §1. They are held out of the task set.
  - Each entry has `task_id`, `source: "HumanEval-X CPP/<n>, declaration + canonical_solution, unedited"` and `cpp`, the verbatim text.

- [ ] **Step 5: Implement the `build_few_shot` check.** `build_dataset` passes `load_humaneval_x(ds["raw_dir"])`. The `FewShotExample.cpp` comment becomes "HumanEval-X's solution, verbatim, verified against the task's C++ tests".

- [ ] **Step 6: Run the tests and check they pass.** Run `.venv/bin/pytest -q -m "not sandbox"`. Expected: PASS.

- [ ] **Step 7: Commit.**
  ```bash
  git add prompts/fewshot/examples.yaml src/transpile_study/dataset/components/few_shot.py src/transpile_study/dataset/select.py \
    src/transpile_study/shared/tasks.py tests/test_few_shot.py docs/superpowers/specs/2026-10-28-corrected-solution-sets-design.md
  git commit -m "Few-shot C++ examples come from HumanEval-X, chosen by a seeded draw"
  ```

### Task 6: Regenerate `data/tasks/` and pin the counts

**Files:**
- Modify: `tests/test_select.py::test_build_dataset_on_fetched_data`
- Regenerate: `data/tasks/` (all files)

**Interfaces:**
- Consumes: everything above. Docker must be available.

- [ ] **Step 1: Update `test_build_dataset_on_fetched_data`.** Read `corrected_outcomes = Counter(r["reference_corrected_outcome"] for r in rows)` from the same `reference_check.csv` rows as `outcomes`. The asserts become:
    ```python
    assert summary["excluded"] == {"c": 41, "d": 2, "few_shot": 3}
    assert summary["kept"] == {"humaneval": 152, "mbpp": 360}
    assert summary["reference_fails"] == 14
    assert summary["reference_corrected"] == 14
    assert outcomes == {"pass": 498, "fail": 14}
    assert corrected_outcomes == {"": 498, "pass": 14}
    assert summary["prompts_corrected"] == 122          # all MBPP; no HumanEval prompt says "cppthon"
    assert summary["corrections"]["global_reference"] == 512 + 3
    assert summary["corrections"]["typing_import"] == 18
    ```

- [ ] **Step 2: Run the slow test.** Run `.venv/bin/pytest -m sandbox tests/test_select.py -q`. It takes about 520 sandbox runs. Expected: PASS.

- [ ] **Step 3: Regenerate the dataset.** Run `.venv/bin/study dataset`. Expected: `kept 512 tasks; excluded 46; wrote data/tasks/tasks.jsonl`.

- [ ] **Step 4: Rerun the harness check.** Run `.venv/bin/study check-harness`. Expected: `checked 512 tasks: 15 stub failures, 1 with contradictory asserts, 13 HumanEval-X non-passes, 9 of 9 corrected HumanEval-X solutions pass`. That makes 139 of 152 published HumanEval-X solutions pass, and 148 with the corrections.
  - On 2026-10-28, a host check with g++ 15 found no stub failures or contradictory asserts among the 40 new tasks: the 38, plus `mbpp_62` and `mbpp_88`. If the sandbox finds any, those tasks stay in the study:
    - add them to `HARNESS_DEFECTS` in `tests/test_harness_check.py`;
    - add them to `report/notes.md`, under "Harness defects";
    - correct the expected numbers in this step and in Task 7.

- [ ] **Step 5: Run the full suite.** Run `.venv/bin/pytest -q`. Expected: all PASS, including the sandbox tests.

- [ ] **Step 6: Commit.**
  ```bash
  git add data/tasks tests/test_select.py
  git commit -m "Dataset: 512 tasks with MBPP sanitized references, 14 corrected references, HumanEval-X few-shot"
  ```

### Task 7: Write-up and plan text follow the code

**Files:**
- Modify: `design_doc.md`, `report/notes.md`, `README.md`
- Modify: `docs/superpowers/plans/2026-10-22-main-run.md`, `docs/superpowers/plans/2026-10-22-main-run-followups.md`
- Modify: `docs/superpowers/specs/2026-10-28-corrected-solution-sets-design.md` (status line)

**Interfaces:**
- Consumes: the numbers from Task 6: 512 tasks (152 + 360); criterion (d) now excludes 2; 14 published reference failures, all corrected; HumanEval-X validation at 139/152 published and 148/152 corrected.

- [ ] **Step 1: Update `design_doc.md`.** Every number follows Task 6 and is scaled from pilot-02's 13.4 GPU-hours per 474 tasks.
  - §4.1:
    - the reference source is MBPP sanitized;
    - criterion (d) excludes `mbpp_56_checks` and `mbpp_627_find_First_Missing` only;
    - the 14 corrected references, with the runs using them;
    - **512 tasks** (152 HumanEval, 360 MBPP);
    - the few-shot hold-out is `HumanEval_14_all_prefixes`, `HumanEval_28_concatenate` and `HumanEval_153_Strongest_Extension`;
    - HumanEval-X validation at 139 published and 148 corrected of 152;
    - HumanEval_71 diagnosed.
  - §4.3: the examples are HumanEval-X's solutions, chosen by a seeded draw, with no `long` signatures and with boilerplate includes.
  - §4.10, §7, §8, §11 and §13, where 474 or derived figures appear:
    - 2,048 LLM calls per configuration and run;
    - about 14.5 GPU-hours per run;
    - about 43 GPU-hours and about 53 h of wall time for 3 runs;
    - the pilot sample stays 60 of the 474.
  - §6.2: oracle input passes its tests for every task.
  - §10: HumanEval-X also supplies the few-shot examples.
  - §13 "Few-shot examples": resolved, as above.

- [ ] **Step 2: Update `report/notes.md`.**
  - Rewrite "Reference check (criterion (b))" for the three causes and the corrected set.
  - Add "MBPP references: sanitized, not the original release", with its effect on criterion (d): 40 to 2, and 38 tasks join.
  - Add "HumanEval-X validation: published and corrected", with its 9 entries and HumanEval_71.
  - In the pilot entries, note that oracle results on `mbpp_406`, `631`, `783`, `478` and `628` came from different references.

- [ ] **Step 3: Update `README.md` counts and `2026-10-22-main-run.md`:**
  - line 12: 512 tasks;
  - Decision 1's "All 474 tasks";
  - Task 19 Step 5: also expect the counts from Task 6;
  - Task 20 Step 1: about 18 h per run, about 53 h for 3;
  - Task 20 Step 5: `calls.jsonl` about 38 MB.

- [ ] **Step 4: Update the follow-ups and the spec.**
  - Follow-ups: replace "Blocks Step 5 …" with a dated "Done 2026-10-28" entry pointing to this plan, and leave the proposal item (new counts, HumanEval-X citation, criterion (b)) open for Nicholas.
  - The spec's status line becomes "Built on <date> by `2026-10-28-corrected-solution-sets.md`".

- [ ] **Step 5: Check for stale counts.** Run `grep -rn "474\|154 HumanEval\|320 MBPP\|1,896" design_doc.md README.md report/notes.md docs/superpowers/plans/2026-10-22-main-run.md`. Expected: only historical mentions, such as the pilot's "60 of the 474" and dated entries.

- [ ] **Step 6: Commit.**
  ```bash
  git add design_doc.md report/notes.md README.md docs/superpowers/plans/2026-10-22-main-run.md \
    docs/superpowers/plans/2026-10-22-main-run-followups.md docs/superpowers/specs/2026-10-28-corrected-solution-sets-design.md
  git commit -m "Write-up follows the 512-task dataset and the corrected solution sets"
  ```

After Task 7, continue with plan Task 19 Step 5: rebuild the image, run the full suite, rerun `study dataset` and `study check-harness`, and check that `git diff data/tasks` is empty.
