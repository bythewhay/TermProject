from transpile_study.detect.components.classify import (
    classify_region,
    parses_as_cpp,
    parses_as_python,
)
from transpile_study.detect.components.regions import (
    Region,
    find_regions,
    is_code_like,
    prose_lines,
)


def kinds(reasoning):
    return [classify_region(r) for r in find_regions(reasoning)]


def test_python_fence():
    text = "Draft:\n```python\nx = 1\n```\nDone."
    (r,) = find_regions(text)
    assert (r.start_line, r.end_line, r.fence, r.text) == (3, 3, "python", "x = 1")
    assert classify_region(r) == "python"


def test_cpp_fence():
    assert kinds("```cpp\nint x = 1;\n```") == ["cpp"]
    assert kinds("```c++\nint x = 1;\n```") == ["cpp"]


def test_untagged_python():
    r = Region(1, 2, "def f(x):\n    return x", "")
    assert classify_region(r) == "python"


def test_untagged_cpp():
    r = Region(1, 3, "for (int i = 0; i < n; i++) {\n  s += i;\n}", "")
    assert classify_region(r) == "cpp"


def test_unfenced_python_in_prose():
    text = "So I think:\ndef f(x):\n    return x\nThat works."
    (r,) = find_regions(text)
    assert (r.start_line, r.end_line, r.fence) == (2, 3, None)
    assert classify_region(r) == "python"


def test_inline_backticks_ignored():
    assert find_regions("Use `x = 1` and `std::vector` here.") == []


def test_pseudocode_is_other():
    r = Region(1, 2, "for each x in list do\n    add x to total", "")
    assert classify_region(r) == "other"
    assert kinds("```\nfor each x in list do\n    add x to total\n```") == ["other"]


def test_think_tags_stripped_and_other_tag():
    assert find_regions("<think>\nplain words\n</think>") == []
    assert kinds("```bash\nls -la\n```") == ["other"]


def test_is_code_like():
    assert is_code_like("    anything")
    assert is_code_like("x = 1;")
    assert is_code_like("if x:")
    assert not is_code_like("Hmm, what about this case?")


def test_parsers():
    assert parses_as_python("if x:")  # retried with a body
    assert not parses_as_python("int x = 1;")
    assert parses_as_cpp("int x = 1;")
    assert not parses_as_cpp("def f(x):\n    return x")


def test_python3_fence_case_insensitive():
    assert kinds("```Python3\nx = 1\n```") == ["python"]
    assert kinds("```c++ extra\nint x;\n```") == ["cpp"]


def test_four_backtick_fence_closes_on_four():
    text = "````python\n```\nx = 1\n````\nprose\n    a = 1\n    b = 2"
    regions = find_regions(text)
    assert [(r.fence, r.start_line, r.end_line) for r in regions] == [
        ("python", 2, 3),
        (None, 6, 7),
    ]


def test_tilde_fence():
    text = "~~~cpp\nint x = 1;\n~~~\nafter"
    (r,) = find_regions(text)
    assert (r.fence, r.text, r.end_line) == ("cpp", "int x = 1;", 2)


def test_unterminated_fence_runs_to_end():
    (r,) = find_regions("intro\n```python\nx = 1\ny = 2")
    assert (r.start_line, r.end_line, r.text) == (3, 4, "x = 1\ny = 2")


def test_line_numbers_after_think_stripping():
    (r,) = find_regions("<think>\n```py\nx = 1\n```\n</think>")
    assert (r.start_line, r.end_line) == (3, 3)


def test_invalid_escape_parses_under_warnings_as_error():
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert parses_as_python("import re\nre.match('\\d+', s)")


def test_deeply_nested_source_is_not_a_parse():
    assert not parses_as_python("x = " + "-" * 200000 + "1")


def test_markdown_list_items_are_not_code_like():
    assert not is_code_like("- test_tup[0] + test_tup[1]")
    assert not is_code_like("  * x = 1;")
    assert not is_code_like("    - a[0]")
    assert not is_code_like("1. x = y + 1")
    assert not is_code_like("12) x[0] == 1")


def test_a_leading_minus_without_a_space_is_still_code_like():
    assert is_code_like("-x + y[0] = 1;")


def test_markdown_lists_form_no_region():
    assert find_regions("Outputs:\n\n- a[0] + a[1]\n- a[1] + a[2]\n- a[2] + a[3]\n") == []


def test_fenced_list_items_stay_a_region():
    (r,) = find_regions("```python\n- a[0] + a[1]\n- a[1] + a[2]\n```")
    assert classify_region(r) == "python"


def test_prose_lines_leave_out_regions_and_fence_markers():
    text = "<think>\nFirst `x` here\n```python\ny = 1\n```\nThen z\n    a = 1\n    b = 2\nEnd\n</think>"
    assert prose_lines(text, find_regions(text)) == ["", "First `x` here", "Then z", "End", ""]
