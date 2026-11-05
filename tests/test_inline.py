import pytest

from transpile_study.detect.components.inline import inline_counts
from transpile_study.detect.components.regions import find_regions


def counts(think, prompt=""):
    out = inline_counts(think, find_regions(think), prompt)
    return out["inline_referenced"], out["inline_new"], out["inline_ambiguous"]


@pytest.mark.parametrize("fragment", [
    "s.isalpha()", "text.split(',')", "words[0].lower()", "x.startswith('a')", "len(s)", "range(0, n)",
    "enumerate(xs)", "isinstance(x, int)", "s[::-1]", "xs[1:3]", "[c for c in s if c]", "def f(x):", "lambda x: x + 1",
    "x ** 2", "x is None", "for c in text:", "split()", "pow(2, -1, p)", "arr[-1]", "arr[ - i - 1]",
])
def test_clear_python_outside_the_prompt_is_new(fragment):
    assert counts(f"Maybe {fragment} would do it.") == (0, 1, 0)


def test_python_in_the_prompt_is_referenced():
    assert counts("It calls i.swapcase() next.", "new[idx] = i.swapcase()\n") == (1, 0, 0)


@pytest.mark.parametrize("fragment", ["a[i : j]", "range(0,  n)"])
def test_a_reference_ignores_spacing(fragment):
    assert counts(f"It uses {fragment} first.", "x = a[i:j]\nfor i in range(0, n):") == (1, 0, 0)


@pytest.mark.parametrize("fragment", ["test_tup[0]", "f(x)", "a == b", "v.size2()", "pow(a, b)", "arr[i - 1]"])
def test_fragments_valid_in_both_languages_are_ambiguous(fragment):
    assert counts(f"Here {fragment} is used.") == (0, 0, 1)


def test_a_both_languages_fragment_in_the_prompt_is_referenced():
    assert counts("Here test_tup[0] is used.", "return test_tup[0] + 1") == (1, 0, 0)


def test_a_whole_line_assignment_without_a_semicolon_is_ambiguous():
    assert counts("Next:\nresult = a + b\nDone.") == (0, 0, 1)


@pytest.mark.parametrize("text", ["std::vector<int> v", "v.push_back(x);", "it->second", "int x = 1;", "O(n) time",
                                  "Hmm, what about this case?", "the result is 5"])
def test_cpp_and_prose_are_not_counted(text):
    assert counts(f"Consider {text}") == (0, 0, 0)


def test_backticked_plain_words_are_not_counted():
    assert counts("The variable `result` is used.") == (0, 0, 0)


def test_backticked_python_counts_once():
    assert counts("Use `s.lower()` first.") == (0, 1, 0)


def test_regions_are_not_counted():
    assert counts("```python\nx = len(s)\n```\n    a = len(b)\n    c = len(d)\n") == (0, 0, 0)


@pytest.mark.parametrize("text", [
    "for example, 15 in binary is 1111. Let's see:", "for cl in 2 to n:", "for length in 2 to n:",
    "the ** operator is power", "including ** and //", "operators ** and %",
    "the stack['x', so check it: then \"[]\" returns",
    "it sees '[', so check it. So for the case in question, \"[]\" returns",
])
def test_english_and_pseudocode_are_not_new_python(text):
    assert counts(f"Well, {text}")[1] == 0


@pytest.mark.parametrize("text, fragment", [
    ("It runs for j in range(i-1, 0, -1) and stops. Then more prose follows here:", "for j in range(i-1, 0, -1)"),
    ("Here 2 ** 3 is eight.", "2 ** 3"),
    ("Then n ** 0.5 is used.", "n ** 0.5"),
])
def test_new_fragments_stop_at_the_code(text, fragment):
    out = inline_counts(text, find_regions(text), "")
    assert out["inline_new"] == 1 and out["inline_new_examples"] == [fragment]


def test_examples_have_no_gaps_where_a_nested_fragment_was():
    text = "It calls out.extend([c for c in s]) next."
    out = inline_counts(text, find_regions(text), "")
    assert "out.extend( )" in out["inline_new_examples"]


def test_new_examples_are_distinct_and_capped():
    think = " ".join(f"len(a{i})" for i in range(30)) + " len(a0)"
    out = inline_counts(think, find_regions(think), "")
    assert out["inline_new"] == 31
    assert len(out["inline_new_examples"]) == 20 and len(set(out["inline_new_examples"])) == 20
