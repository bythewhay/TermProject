from transpile_study.shared.extract import defines_function, extract_answer, split_reasoning


def test_split_reasoning_separates_think_span_from_answer():
    raw = "<think>\nlet me see\n</think>\n\n```cpp\nlong f() { return 1; }\n```"
    assert split_reasoning(raw) == ("<think>\nlet me see\n</think>", "\n\n```cpp\nlong f() { return 1; }\n```")


def test_split_reasoning_without_think_tags_is_all_answer():
    assert split_reasoning("```cpp\nx\n```") == ("", "```cpp\nx\n```")


def test_split_reasoning_unterminated_think_has_no_answer():
    # A call truncated inside its reasoning never reaches the visible answer.
    assert split_reasoning("<think>\nstill thinking") == ("<think>\nstill thinking", "")


def test_code_inside_reasoning_is_never_the_answer():
    raw = "<think>\n```cpp\nlong f(long x) { return x; }\n```\n</think>\n\nI cannot answer."
    assert extract_answer(raw, "cpp", "f").status == "no_code_block"


def test_single_block_is_extracted():
    raw = "<think>\n\n</think>\n\n```cpp\nlong f(long x) {\n    return x + 1;\n}\n```"
    result = extract_answer(raw, "cpp", "f")
    assert result.status == "ok"
    assert result.code == "long f(long x) {\n    return x + 1;\n}"


def test_multiple_blocks_pick_the_one_defining_the_target():
    raw = (
        "```cpp\nstd::cout << g(3);\n```\n"
        "```cpp\nlong helper(long y) { return y; }\nlong g(long x) { return helper(x); }\n```"
    )
    result = extract_answer(raw, "cpp", "g")
    assert result.status == "ok"
    assert result.code.startswith("long helper(long y)")


def test_multiple_blocks_pick_matching_language():
    raw = "```python\ndef f(x):\n    return x\n```\n```c++\nlong f(long x) { return x; }\n```"
    result = extract_answer(raw, "cpp", "f")
    assert result.status == "ok"
    assert result.code == "long f(long x) { return x; }"


def test_multiple_blocks_none_defining_target_fails():
    raw = "```cpp\nint a = 1;\n```\n```cpp\nint b = 2;\n```"
    assert extract_answer(raw, "cpp", "f").status == "no_target_block"


def test_main_function_is_a_failure():
    raw = "```cpp\nlong f(long x) { return x; }\nint main() { return f(1); }\n```"
    assert extract_answer(raw, "cpp", "f").status == "extra_main"


def test_target_inside_class_is_interface_mismatch():
    raw = "```cpp\nclass Solution {\npublic:\n    long f(long x) { return x; }\n};\n```"
    assert extract_answer(raw, "cpp", "f").status == "in_class_or_namespace"


def test_target_inside_namespace_is_interface_mismatch():
    raw = "```cpp\nnamespace sol {\nlong f(long x) { return x; }\n}\n```"
    assert extract_answer(raw, "cpp", "f").status == "in_class_or_namespace"


def test_braces_in_strings_and_comments_do_not_count_as_nesting():
    raw = '```cpp\n// a stray { in a comment\nconst char* s = "{";\nchar c = \'{\';\nlong f(long x) { return x; }\n```'
    assert extract_answer(raw, "cpp", "f").status == "ok"


def test_python_block_is_extracted():
    raw = "```py\nfrom typing import List\n\ndef f(xs: List[int]) -> int:\n    return min(xs)\n```"
    result = extract_answer(raw, "python", "f")
    assert result.status == "ok"
    assert result.code.startswith("from typing import List")


def test_python_method_inside_class_is_interface_mismatch():
    raw = "```python\nclass Solution:\n    def f(self, x):\n        return x\n```"
    assert extract_answer(raw, "python", "f").status == "in_class_or_namespace"


def test_defines_function():
    assert defines_function("inline int f(int x) {\nreturn x;\n}", "cpp", "f")
    assert not defines_function("inline int g(int x) {\nreturn x;\n}", "cpp", "f")
    assert defines_function("def f(x):\n    return x\n", "python", "f")
    assert not defines_function("x = f(1)\n", "python", "f")
