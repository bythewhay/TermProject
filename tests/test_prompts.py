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
