from transpile_study.shared.inference.client import split_token_counts


def words(text: str) -> int:
    return len(text.split())


def test_thinking_off_charges_everything_to_output():
    # With thinking off, the empty <think></think> block comes from the prompt, not the model.
    raw = "<think>\n\n</think>\n\n```cpp\nlong f();\n```"
    assert split_token_counts(raw, completion_tokens=12, thinking=False, count_tokens=words) == (0, 12)


def test_thinking_on_splits_at_think_span():
    raw = "<think> a b c </think> code here"
    assert split_token_counts(raw, completion_tokens=8, thinking=True, count_tokens=words) == (5, 3)


def test_truncated_reasoning_is_all_reasoning():
    raw = "<think> a b c d e f"
    assert split_token_counts(raw, completion_tokens=6, thinking=True, count_tokens=words) == (6, 0)
