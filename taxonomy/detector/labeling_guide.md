# Labeling guide: Python drafts in reasoning traces

**Status: confirmed by Nicholas on 2026-11-04, before any labeling.** The definitions come from design doc §6.3. Items marked **(Claude's call)** fill gaps in §6.3. Once labeling starts, this guide doesn't change for that set.

## The question

Did the model write Python code in its reasoning, beyond quoting Python it was given? Answer per trace, in `has_draft`: `yes` or `no`.

## Before you start

- Label without seeing the detector's output. Don't open `detections.jsonl` or run `study detect` or `study detector-eval` until the set is labeled.
- Each trace is `traces/<trace_id>.txt`. The `trace_id` in `labels.csv` is the filename without `.txt`, and it shows the kind: `C0`, `B` or `BO`.
- The prompt the model received is in `prompts/<trace_id>.json`, and `study detector-label` shows it beside the reasoning. In B and BO traces, the text after the `PROMPT PYTHON (not part of the reasoning)` line is the same Python. Use either for comparison, and never count them as part of the trace.

## What counts as code

A **code region** is either of these:
- a fenced block of any length;
- two or more consecutive code-like lines without a fence.

Code inside a sentence of prose is an **inline mention**, not a region.

Decide the language of each region. C++ never counts, however Python-like its logic. If a region could be either language, ask whether it would parse as Python: if it would and it has no C++ markers such as `;`, `std::` or typed declarations, treat it as Python **(Claude's call)**.

## Kinds

Record every kind you see in `kinds`, separated by `;`. `detector-eval` reads only `has_draft`; `kinds` and `notes` are for tuning the rules.

| Kind | Meaning | Makes `has_draft` yes? |
| :--- | :--- | :--- |
| `draft` | Python with no counterpart in the prompt | Yes |
| `rewrite` | A prompt line recognizably changed: a renamed variable, a changed expression or changed logic | Yes |
| `quotation` | A prompt line repeated, apart from whitespace, comments or a trivial difference | No |
| `pseudocode` | Code-like steps that would not parse as Python | No |
| `inline` | Python syntax inside a sentence | No |

## Deciding `has_draft`

**C0:** the prompt has no Python code, so any Python region means `yes`. That includes Python the model seems to recall from memory. The one exception is `>>>` example lines copied from the prompt, which are quotation (below).

**B and BO:** compare each Python region with the prompt's Python, line by line. If any line in a region is a `rewrite` or a `draft`, answer `yes`. If every region is pure quotation, answer `no`.

## Hard cases

- **`>>>` example lines in C0 prompts:** many C++ prompts carry comment lines such as `// >>> f(("Hi"))` and the expected result. If the model copies them into its reasoning, with or without the `//`, record `quotation`; they don't make `has_draft` yes **(Nicholas)**. A changed example, or one that isn't in the prompt, follows the normal rule.
- **Markdown list items:** a bulleted or numbered line is prose, even if it contains code-like syntax, so record `inline`. It doesn't form a region with neighboring list items. Code inside a fenced block is unaffected **(Nicholas, added 2026-11-04 during labeling of the development set)**.
- **Excerpts with `...`:** a bare `...` line marks skipped code, so ignore it. If every other line is copied from the prompt, it's a `quotation`. If any other line is changed or new, the normal rule applies **(Nicholas, added 2026-11-04 after the development set was labeled)**. An `...` in place of part of a line, such as `re.finditer(...)` or `for num in ...:`, counts the same way, and so does joining two prompt lines into one **(Nicholas, added 2026-11-13 after the held-out set was scored)**. A line that isn't in the prompt, such as an `else:` added before the `...`, is new, so the normal rule applies **(Nicholas, added 2026-11-13 after the held-out set was scored)**.
- **Pseudocode that happens to be valid Python:** it counts as Python (§6.3). This applies to code-like steps only. A value table (`0 | 0`), a table of constants (`X = 10`), math written as cases (`if n is even: m*(m+1)`) or C++ written as steps (`first_str = get<0>(tuple)`) is not Python, even when it parses **(Nicholas, added 2026-11-13 after the held-out set was scored)**.
- **Mostly Python, but part of it won't parse:** if a stretch mixes Python-like lines with lines such as `for i from 2 to n:`, the stretch is `pseudocode`, so `no` **(Nicholas, added 2026-11-04 after the development set was labeled)**.
- **New inline Python:** when you record `inline` for a fragment with clear Python syntax that isn't in the prompt, such as `result = [c for c in s if c.isupper()]`, add `new-inline` to `notes`. Fragments valid in both languages, such as `test_tup[0]`, don't get the note. `has_draft` stays `no` **(Nicholas, added 2026-11-04 after the development set was labeled)**.
- **Quotation with one changed line:** `yes`. One changed line is enough for that region to count.
- **Trivial differences:** dropped type hints, dropped parentheses around a tuple, and shorthand such as `j += 1` for `j = j + 1` are trivial, so the line is `quotation` **(Nicholas, added 2026-11-13 after the held-out set was scored)**.
- **A single unfenced line of Python:** `no`, record it as `inline`, since it is not a region **(Claude's call)**.
- **Python-style example calls,** such as two lines like `first_Digit(123)` and `first_Digit(5)`: apply the normal rule, so two consecutive lines form a region. If they are not in the prompt, answer `yes` and say so in `notes` **(Claude's call)**.
- **A trace that was cut off:** label what is there **(Claude's call)**.
- **Still unsure:** choose the closest answer and start `notes` with `unsure:`, so the case can be reviewed when the rules are tuned **(Claude's call)**.
