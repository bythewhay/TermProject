# Harness-defect tasks

16 task(s) whose test harness does not compile against a stub, or whose asserts expect different results for the same call, read from data/tasks/harness_validation.csv. Run directories: runs/main/run-1, runs/main/run-2, runs/main/run-3.

## Defect per task

A compile cause for a stub that does not compile; `contradictory_asserts` for a test program no solution can pass.

| task | defect | detail |
|---|---|---|
| HumanEval_103_rounded_avg | union_type_undefined | main.cpp:3:1: error: ‘Union_std_string_long’ does not name a type |
| HumanEval_125_split_words | union_type_undefined | main.cpp:3:1: error: ‘Union_std_vector_std_string__long’ does not name a type |
| HumanEval_137_compare_one | union_type_undefined | main.cpp:3:1: error: ‘Union_long_float_std_string_std_nullopt’ does not name a type |
| HumanEval_92_any_int | contradictory_asserts | test program lines 12, 13 |
| mbpp_230_replace_blank | keyword_parameter | main.cpp:3:45: error: two or more data types in declaration of ‘parameter’ |
| mbpp_253_count_integer | union_type_undefined | main.cpp:3:32: error: ‘Union_long_std_string_float’ was not declared in this scope |
| mbpp_278_count_first_elements | union_type_undefined | main.cpp:3:39: error: ‘Union_long_std_tuple_long’ was not declared in this scope |
| mbpp_294_max_val | other_compile_error | main.cpp:7:129: error: no matching function for call to ‘std::__cxx11::basic_string<char>::basic_string(int)’ |
| mbpp_297_flatten_list | union_type_undefined | main.cpp:3:44: error: ‘Union_long_std_vector_long_’ was not declared in this scope |
| mbpp_410_min_val | other_compile_error | main.cpp:7:129: error: no matching function for call to ‘std::__cxx11::basic_string<char>::basic_string(int)’ |
| mbpp_419_round_and_sum | union_type_undefined | main.cpp:3:32: error: ‘Union_float_long’ was not declared in this scope |
| mbpp_462_combinations_list | union_type_undefined | main.cpp:3:13: error: ‘Union_std_vector_std_nullopt__std_vector_std_string_’ was not declared in this scope |
| mbpp_563_extract_values | broken_test_literal | main.cpp:6:31: error: inconsistent user-defined literal suffixes ‘Python’ and ‘PHP’ in string literal |
| mbpp_568_empty_list | other_compile_error | main.cpp:3:40: error: type/value mismatch at argument 1 in template parameter list for ‘template<class _Key, class _Tp, class _Compare, class _Alloc> class std::map’ |
| mbpp_585_expensive_items | other_compile_error | main.cpp:8:302: error: no matching function for call to ‘std::map<std::__cxx11::basic_string<char>, std::__cxx11::basic_string<char> >::map(<brace-enclosed initializer list>)’ |
| mbpp_65_recursive_list_sum | union_type_undefined | main.cpp:3:37: error: ‘Union_long_std_vector_long_’ was not declared in this scope |

## Attempts by cause

Per task, condition and configuration, counted across runs. `pass` is an attempt that passed anyway; `runtime_failure` and `early_failure` are failures other than a compile error.

| task | condition | configuration | pass | union_type_undefined | union_type_mismatch | invalid_type | keyword_parameter | broken_test_literal | other_compile_error | runtime_failure | early_failure |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HumanEval_103_rounded_avg | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| HumanEval_103_rounded_avg | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| HumanEval_103_rounded_avg | A | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_103_rounded_avg | A_oracle | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_103_rounded_avg | A_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_103_rounded_avg | A_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_103_rounded_avg | B | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_103_rounded_avg | B | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_103_rounded_avg | B | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_103_rounded_avg | B_oracle | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_103_rounded_avg | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_103_rounded_avg | B_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_103_rounded_avg | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_103_rounded_avg | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_103_rounded_avg | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| HumanEval_125_split_words | A | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_125_split_words | A | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_125_split_words | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| HumanEval_125_split_words | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| HumanEval_125_split_words | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| HumanEval_125_split_words | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| HumanEval_125_split_words | B | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_125_split_words | B | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_125_split_words | B | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_125_split_words | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_125_split_words | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_125_split_words | B_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_125_split_words | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_125_split_words | C0 | few-shot | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| HumanEval_125_split_words | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_137_compare_one | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_137_compare_one | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| HumanEval_137_compare_one | A | thinking | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| HumanEval_137_compare_one | A_oracle | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_137_compare_one | A_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_137_compare_one | A_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_137_compare_one | B | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_137_compare_one | B | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_137_compare_one | B | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_137_compare_one | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_137_compare_one | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_137_compare_one | B_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_137_compare_one | C0 | baseline | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_137_compare_one | C0 | few-shot | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_137_compare_one | C0 | thinking | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| HumanEval_92_any_int | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_92_any_int | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_92_any_int | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_92_any_int | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_92_any_int | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_92_any_int | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_92_any_int | B | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_92_any_int | B | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_92_any_int | B | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_92_any_int | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_92_any_int | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_92_any_int | B_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_92_any_int | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| HumanEval_92_any_int | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| HumanEval_92_any_int | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| mbpp_230_replace_blank | A | baseline | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | A | few-shot | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | A | thinking | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | A_oracle | baseline | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | A_oracle | few-shot | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | A_oracle | thinking | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | B | baseline | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | B | few-shot | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | B | thinking | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| mbpp_230_replace_blank | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_230_replace_blank | B_oracle | few-shot | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | B_oracle | thinking | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 0 |
| mbpp_230_replace_blank | C0 | baseline | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | C0 | few-shot | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_230_replace_blank | C0 | thinking | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mbpp_253_count_integer | A | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_253_count_integer | A | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_253_count_integer | A | thinking | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| mbpp_253_count_integer | A_oracle | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_253_count_integer | A_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_253_count_integer | A_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_253_count_integer | B | baseline | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| mbpp_253_count_integer | B | few-shot | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| mbpp_253_count_integer | B | thinking | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| mbpp_253_count_integer | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_253_count_integer | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_253_count_integer | B_oracle | thinking | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| mbpp_253_count_integer | C0 | baseline | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_253_count_integer | C0 | few-shot | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_253_count_integer | C0 | thinking | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | A | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | A | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | A | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | A_oracle | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | A_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | A_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | B | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | B | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | B | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | B_oracle | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | B_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | B_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_278_count_first_elements | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_278_count_first_elements | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_278_count_first_elements | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_294_max_val | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_294_max_val | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_294_max_val | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_294_max_val | B | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | B | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | B | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | B_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_294_max_val | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | B | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | B | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_297_flatten_list | B | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_297_flatten_list | B_oracle | baseline | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| mbpp_297_flatten_list | B_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_297_flatten_list | B_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_297_flatten_list | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_297_flatten_list | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_410_min_val | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 |
| mbpp_410_min_val | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_410_min_val | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_410_min_val | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_410_min_val | B | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | B | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | B | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | B_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_410_min_val | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_419_round_and_sum | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_419_round_and_sum | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_419_round_and_sum | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_419_round_and_sum | A_oracle | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_419_round_and_sum | A_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_419_round_and_sum | A_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_419_round_and_sum | B | baseline | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_419_round_and_sum | B | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_419_round_and_sum | B | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_419_round_and_sum | B_oracle | baseline | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| mbpp_419_round_and_sum | B_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_419_round_and_sum | B_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_419_round_and_sum | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| mbpp_419_round_and_sum | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| mbpp_419_round_and_sum | C0 | thinking | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| mbpp_462_combinations_list | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_462_combinations_list | A | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_462_combinations_list | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_462_combinations_list | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_462_combinations_list | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_462_combinations_list | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_462_combinations_list | B | baseline | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| mbpp_462_combinations_list | B | few-shot | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| mbpp_462_combinations_list | B | thinking | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| mbpp_462_combinations_list | B_oracle | baseline | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| mbpp_462_combinations_list | B_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_462_combinations_list | B_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_462_combinations_list | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_462_combinations_list | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_462_combinations_list | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_563_extract_values | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_563_extract_values | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_563_extract_values | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_563_extract_values | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_563_extract_values | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_563_extract_values | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_563_extract_values | B | baseline | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| mbpp_563_extract_values | B | few-shot | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| mbpp_563_extract_values | B | thinking | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| mbpp_563_extract_values | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| mbpp_563_extract_values | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| mbpp_563_extract_values | B_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| mbpp_563_extract_values | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| mbpp_563_extract_values | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| mbpp_563_extract_values | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| mbpp_568_empty_list | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_568_empty_list | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_568_empty_list | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_568_empty_list | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_568_empty_list | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_568_empty_list | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_568_empty_list | B | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_568_empty_list | B | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_568_empty_list | B | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_568_empty_list | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_568_empty_list | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_568_empty_list | B_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_568_empty_list | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_568_empty_list | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_568_empty_list | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | A | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_585_expensive_items | A | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_585_expensive_items | A | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_585_expensive_items | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | B | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | B | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | B | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | B_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | B_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | B_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_585_expensive_items | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_65_recursive_list_sum | A | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_65_recursive_list_sum | A | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_65_recursive_list_sum | A | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_65_recursive_list_sum | A_oracle | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_65_recursive_list_sum | A_oracle | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_65_recursive_list_sum | A_oracle | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| mbpp_65_recursive_list_sum | B | baseline | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_65_recursive_list_sum | B | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_65_recursive_list_sum | B | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_65_recursive_list_sum | B_oracle | baseline | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| mbpp_65_recursive_list_sum | B_oracle | few-shot | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_65_recursive_list_sum | B_oracle | thinking | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| mbpp_65_recursive_list_sum | C0 | baseline | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_65_recursive_list_sum | C0 | few-shot | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| mbpp_65_recursive_list_sum | C0 | thinking | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |

## Headline metrics with and without these tasks

Combined subset. 'All tasks' covers 512 tasks, 'without defects' 496.

| configuration | condition | tasks, all tasks | solved per run, all tasks | pass@1, all tasks | tokens per correct (total), all tasks | seconds per correct, all tasks | tasks, without defects | solved per run, without defects | pass@1, without defects | tokens per correct (total), without defects | seconds per correct, without defects |
|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | 512 | 349/353/363 | 0.6934 | 508.3 | 3.295 | 496 | 349/353/363 | 0.7157 | 482.1 | 3.146 |
| baseline | A | 512 | 69/64/71 | 0.1328 | 2186 | 14.33 | 496 | 69/64/71 | 0.1371 | 2120 | 13.92 |
| baseline | B | 512 | 187/182/186 | 0.3613 | 1750 | 10.04 | 496 | 186/181/186 | 0.3716 | 1672 | 9.492 |
| baseline | A_oracle | 512 | 100/100/100 | 0.1953 | 0 | 4.357 | 496 | 100/100/100 | 0.2016 | 0 | 4.234 |
| baseline | B_oracle | 512 | 249/243/241 | 0.4772 | 692.9 | 5.254 | 496 | 249/243/241 | 0.4926 | 647.4 | 4.878 |
| few-shot | C0 | 512 | 356/347/346 | 0.6829 | 1894 | 3.098 | 496 | 356/347/346 | 0.705 | 1824 | 2.957 |
| few-shot | A | 512 | 72/75/77 | 0.1458 | 7334 | 11.95 | 496 | 72/75/77 | 0.1505 | 7103 | 11.58 |
| few-shot | B | 512 | 320/320/325 | 0.6283 | 3587 | 5.654 | 496 | 320/320/325 | 0.6485 | 3440 | 5.143 |
| few-shot | A_oracle | 512 | 100/100/100 | 0.1953 | 0 | 4.357 | 496 | 100/100/100 | 0.2016 | 0 | 4.234 |
| few-shot | B_oracle | 512 | 410/409/406 | 0.7975 | 1518 | 3.889 | 496 | 410/409/406 | 0.8233 | 1471 | 3.79 |
| thinking | C0 | 512 | 403/403/415 | 0.7949 | 3844 | 33.73 | 496 | 403/403/415 | 0.8206 | 3612 | 31.65 |
| thinking | A | 512 | 74/72/77 | 0.1452 | 1.624e+04 | 141.2 | 496 | 74/72/77 | 0.1499 | 1.576e+04 | 137.1 |
| thinking | B | 512 | 322/321/326 | 0.6309 | 7890 | 67.41 | 496 | 322/320/326 | 0.6505 | 7599 | 64.93 |
| thinking | A_oracle | 512 | 100/100/100 | 0.1953 | 0 | 4.357 | 496 | 100/100/100 | 0.2016 | 0 | 4.234 |
| thinking | B_oracle | 512 | 358/356/378 | 0.7109 | 3962 | 34.85 | 496 | 358/356/378 | 0.7339 | 3783 | 33.26 |
