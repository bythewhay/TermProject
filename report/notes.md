# Writeup Notes

Running notes for the final report: changes made to the published benchmark, method decisions that differ from `design_doc.md`, and findings to report. Each entry says what was found, how it was checked, and where the change is made. Checks dated 2026-10-23 compiled MultiPL-E's harnesses with the host's g++ 15.2 (`-std=c++17 -fsyntax-only`); the sandbox's compiler will be pinned separately.

## Harness: functions named like std algorithms

**Finding.** Six kept tasks name their function after a standard-library algorithm: `mbpp_105_count`, `mbpp_292_find`, `HumanEval_126_is_sorted`, `HumanEval_35_max_element`, `HumanEval_69_search`, `HumanEval_34_unique`. MultiPL-E's test program refers to the function without qualification (`auto candidate = max_element;`). If the code under test contains `using namespace std;`, that reference becomes ambiguous with `std::max_element`, and the test program fails to compile ("unable to deduce 'auto' from 'std::max_element'") even when the solution is correct.

**Check.** All 474 kept harnesses were compiled against a stub of their published signature, preceded by `#include <bits/stdc++.h>` and `using namespace std;`. These six were the only tasks that failed for this reason. With the reference written as `::max_element`, all six compile and pass.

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

**Decision.** These tasks stay in the experiment (474 tasks), so the reported costs include what each pipeline spends on them. Some can still pass. A C0 answer that copies the union definition from its prompt compiles, and so does any answer that renames the `char` parameter. B, B-oracle, and py2many never see the union definitions, and no answer can repair `mbpp_563`'s test program. After the runs, `study classify-failures` assigns every attempt on these tasks a cause from its compiler output, and the report gives the headline metrics both with and without them. None of the 15 were in the pilot-01 sample.

## Prompt correction: "cppthon"

MultiPL-E's C++ prompts say "cppthon" where the Python originals say "python", a side effect of MultiPL-E's language-name substitution. It occurs in 133 of the 558 prompts and in 97 of the 474 kept tasks, all of them MBPP (for example, "Write a cppthon function to identify non-prime numbers."). There are 139 occurrences: 123 in prose and 16 inside URLs.

`study dataset` replaces it with "C++" in prose and with "python" inside URLs, which restores the original links. Every change is listed in `data/tasks/corrections.csv`. Only C0 prompt text changes, including the C0 few-shot example for `mbpp_62_smallest_num`; S1 prompts, translation prompts, signatures, and tests are unchanged.

The reason for the change: §4.8 requires the C0 and stage-1 prompts to differ only in the language. The misspelling also names Python in exactly the condition where spontaneous Python drafting is measured. pilot-01 used the uncorrected prompts on 11 of its 60 tasks, so the C0 comparison between pilot-01 and pilot-02 uses the other 49.
