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

**Change.** The adapter wraps py2many's output in `namespace tool { … }`, with its `#include` lines kept above. A wrapper with the harness's exact signature calls `tool::NAME`. Generated code is still never edited. This also allows the generated function's name to differ from the harness's (next note), and it covers HumanEval-X's five misspelled function names (`filp_case`, `iscuber`, `solutions`, `get_matrix_triples`, `int_to_mini_romank`) during harness validation. Design doc §4.7 needs updating to match.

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

**Decision.** These tasks stay in the experiment, so the reported costs include what each pipeline spends on them. Some can still pass. A C0 answer that copies the union definition from its prompt compiles, and so does any answer that renames the `char` parameter. B, B-oracle, and py2many never see the union definitions, and no answer can repair `mbpp_563`'s test program. After the runs, `study classify-failures` assigns every attempt on these tasks a cause from its compiler output, and the report gives the headline metrics both with and without them. None of the 15 were in the pilot-01 sample.

**A 16th defect: asserts that contradict each other.** `study check-harness` also compares every pair of asserts in a test program. `HumanEval_92_any_int`'s test program compiles but cannot be passed. The Python tests check `candidate(3, 4, 7) == True` and `candidate(3.0, 4, 7) == False`, which tell an int from a float. MultiPL-E's C++ signature takes three `float`s, so both become the same call (`float(3)` and `3.0f`) with opposite expected results. Of the 1,969 asserts in the 442 kept test programs, this is the only such pair. Whole-number float literals were compared by value, other text exactly. The task stays in the experiment and is treated like the other 15: `classify-failures` counts it among the defect tasks, and the report marks it. Unlike them, it was in the pilot-01 sample, so every pilot attempt on it failed regardless of the answer.

## Prompt correction: "cppthon"

MultiPL-E's C++ prompts say "cppthon" where the Python originals say "python", a side effect of MultiPL-E's language-name substitution. It occurs in 133 of the 558 prompts, in 94 of the 442 kept tasks, and in the few-shot example `mbpp_62_smallest_num`, all of them MBPP (for example, "Write a cppthon function to identify non-prime numbers."). There are 139 occurrences: 123 in prose and 16 inside URLs.

`study dataset` replaces it with "C++" in prose and with "python" inside URLs, which restores the original links. Every change is listed in `data/tasks/corrections.csv`. Only C0 prompt text changes, including the C0 few-shot example for `mbpp_62_smallest_num`; S1 prompts, translation prompts, signatures, and tests are unchanged.

The reason for the change: §4.8 requires the C0 and stage-1 prompts to differ only in the language. The misspelling also names Python in exactly the condition where spontaneous Python drafting is measured. pilot-01 used the uncorrected prompts on 11 of its 60 tasks. 57 of the 60 are still kept (see criterion (b) below), 10 of them corrected, so the C0 comparison between pilot-01 and pilot-02 uses the other 47.

## Prompt correction: missing typing imports

**Finding.** Nine kept MBPP tasks have typed Python prompts that use `Union[...]` in the signature while importing only `List, Dict, Tuple` from `typing`: `mbpp_65_recursive_list_sum`, `mbpp_253_count_integer`, `mbpp_278_count_first_elements`, `mbpp_294_max_val`, `mbpp_297_flatten_list`, `mbpp_410_min_val`, `mbpp_419_round_and_sum`, `mbpp_462_combinations_list`, `mbpp_585_expensive_items`. Defining such a function raises `NameError`. The reference built from the prompt failed the same way, so selection criterion (b) excluded all nine. All nine are among the 15 harness-defect tasks above, which the study keeps. Across all 558 prompts, 33 use `Union`, `Optional` or `Any` without importing it. The other 24 are excluded by criterion (c) anyway.

**Change.** `study dataset` appends the missing names to the prompt's `from typing import` line, in both the stage-1 Python prompt and the reference built from it. It records each change as `typing_import` in `data/tasks/corrections.csv`. With the import added, all nine references pass their Python tests and the tasks are kept. This changes S1 prompt text for these nine tasks only. C0 prompts, signatures, and tests are unchanged. None of the nine were in the pilot-01 sample.

## Selection criterion (b): 32 tasks whose reference fails MultiPL-E's tests

**Finding.** Design doc §4.1 says 474 tasks remain after criteria (a), (c) and (d), assuming that every reference passes its own tests. `study dataset` checks criterion (b) by running each reference against MultiPL-E's typed Python tests in the sandbox. After the import correction above, 32 references fail: `HumanEval_151_double_the_difference` and 31 MBPP tasks. All 32 are listed with their reason in `data/tasks/exclusions.csv`. MultiPL-E adapted these tests to typed signatures, and MBPP's reference code does not follow the adapted signature. For example:
* the reference returns a message string where the tests expect a bool, as in `text_match_*` returning `'Found a match!'`;
* the reference returns a tuple or `str(...)` where the tests expect a list;
* `mbpp_92_is_undulating` takes a string, but the adapted tests pass an int.

The C++ harnesses follow the adapted signatures, so these tasks are well-formed for C0, A, and B. They are not well-formed for A-oracle and B-oracle, whose input is the failing reference.

**Decision.** Following criterion (b) as written, they are excluded from the whole study, as criterion (d) does for its 40 tasks. **442 tasks remain** (153 HumanEval, 289 MBPP), and 474 = 442 + 32. The design doc's task counts (§4.1) and its GPU-hour projection (§8) need updating to match: the projection scales by 442/474. pilot-01's sample has three of the 32 (`mbpp_406_find_Parity`, `mbpp_631_replace_spaces`, `mbpp_783_rgb_to_hsv`). Runs using that sample warn and skip them, so pilot-02 covers 57 tasks, and pilot comparisons use those 57.

