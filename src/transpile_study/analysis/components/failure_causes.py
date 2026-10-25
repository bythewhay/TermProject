"""Why attempts fail on the tasks whose published test harness does not compile or cannot be passed."""
from __future__ import annotations

import re

CAUSES = ("pass", "union_type_undefined", "union_type_mismatch", "invalid_type", "keyword_parameter",
          "broken_test_literal", "other_compile_error", "runtime_failure", "early_failure")

RUNTIME_OUTCOMES = ("sanitizer_error", "timeout", "failed_test")
EARLY_OUTCOMES = ("truncation", "extraction", "transpiler_rejection")

Q = "['\u2018\u2019]"   # g++ prints straight or curly quotes depending on the locale
_UNDEFINED = re.compile(r"Union_\w+.*(does not name a type|was not declared)")
_MISMATCH_TEXT = f"no match for {Q}operator==|conversion from|redefinition"
_MISMATCH = re.compile(f"Union_.*({_MISMATCH_TEXT})|({_MISMATCH_TEXT}).*Union_")
_INVALID_TYPE = re.compile(r"error:.*std::nullopt")
_KEYWORD = re.compile(f"two or more data types in declaration of|before {Q}char{Q}")
_LITERAL = re.compile(r"user-defined literal|unable to find string literal operator")


def compile_cause(log: str) -> str:
    """The first matching cause for a compiler log, checked line by line in the order of CAUSES."""
    lines = (log or "").splitlines()
    for cause, pattern in (("union_type_undefined", _UNDEFINED), ("union_type_mismatch", _MISMATCH),
                           ("invalid_type", _INVALID_TYPE), ("keyword_parameter", _KEYWORD),
                           ("broken_test_literal", _LITERAL)):
        if any(pattern.search(line) for line in lines):
            return cause
    return "other_compile_error"


def attempt_cause(record: dict) -> str:
    """One of CAUSES for an eval record."""
    outcome = record["outcome"]
    if outcome == "pass":
        return "pass"
    if outcome == "compile_error":
        return compile_cause(record.get("log") or "")
    if outcome in RUNTIME_OUTCOMES:
        return "runtime_failure"
    if outcome in EARLY_OUTCOMES:
        return "early_failure"
    raise ValueError(f"unknown outcome {outcome!r}")
