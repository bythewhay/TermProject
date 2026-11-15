import pytest

from transpile_study.shared.prompts import build_messages, render


def test_render_substitutes_placeholders():
    assert render("A {{x}} and {{y}}.", x="1", y="2") == "A 1 and 2."


def test_render_rejects_missing_values():
    with pytest.raises(KeyError):
        render("A {{x}} and {{y}}.", x="1")


def test_render_does_not_expand_placeholders_inside_values():
    assert render("{{a}}|{{b}}", a="{{b}}", b="B") == "{{b}}|B"


def test_build_messages_puts_examples_as_prior_turns():
    messages = build_messages("SYS", "Q", examples=[("q1", "a1"), ("q2", "a2")])
    assert messages == [
        {"role": "system", "content": "SYS"},
        {"role": "user", "content": "q1"},
        {"role": "assistant", "content": "a1"},
        {"role": "user", "content": "q2"},
        {"role": "assistant", "content": "a2"},
        {"role": "user", "content": "Q"},
    ]


def test_follow_up_translation_prompts_carry_c0s_includes_and_render_fully():
    """The header prompt is the frozen translation prompt plus C0's two #include lines, nothing else
    (report/followup-translation-prompt.md). The clarified prompts render without leftover fields."""
    from pathlib import Path

    from transpile_study.shared.prompts import load_template, render
    frozen = Path("prompts/translate_py_cpp.txt").read_text()
    headers = Path("prompts/translate_py_cpp_headers.txt").read_text()
    assert headers == frozen.replace("```cpp\n{{cpp_signature}}", "```cpp\n#include<assert.h>\n#include<bits/stdc++.h>\n{{cpp_signature}}")
    for name in ("translate_py_cpp_headers", "translate_py_cpp_clarified", "translate_py_cpp_clarified_oracle"):
        text = render(load_template(f"prompts/{name}.txt"), cpp_signature="long f(long x)", python_code="def f(x): ...")
        assert "{{" not in text and "#include<bits/stdc++.h>\nlong f(long x)" in text
