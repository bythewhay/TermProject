import pytest

from transpile_study.shared.cpp import assemble, classify, cpp_harness, evaluate_cpp
from transpile_study.shared.sandbox.runner import SandboxResult, StepResult

PROMPT = "#include<assert.h>\n#include<bits/stdc++.h>\n// Doc.\nlong f(long x) {\n"
TESTS = "}\nint main() {\n    auto candidate = ::f;\n    assert(candidate(1) == 2);\n}\n"


def test_harness_is_prompt_includes_then_tests_without_the_closing_brace():
    assert cpp_harness(PROMPT, TESTS) == (
        "#include<assert.h>\n#include<bits/stdc++.h>\nint main() {\n    auto candidate = ::f;\n    assert(candidate(1) == 2);\n}\n")


def test_generated_code_comes_before_the_harness():
    tu = assemble("long f(long x) { return x + 1; }", cpp_harness(PROMPT, TESTS))
    assert tu.index("long f") < tu.index("#include<assert.h>")


def r(name, exit_code=0, timed_out=False, stderr=""):
    return StepResult(name, None if timed_out else exit_code, timed_out, 0.1, "", stderr)


@pytest.mark.parametrize("steps, outcome, detail", [
    ([r("compile", 1, stderr="error: 'vector' was not declared")], "compile_error", None),
    ([r("compile", timed_out=True)], "compile_error", "compile_timeout"),
    ([r("compile"), r("run", timed_out=True)], "timeout", None),
    ([r("compile"), r("run", 1, stderr="==1==ERROR: AddressSanitizer: heap-buffer-overflow")], "sanitizer_error", "asan"),
    ([r("compile"), r("run", 23, stderr="==1==ERROR: LeakSanitizer: detected memory leaks")], "sanitizer_error", "lsan"),
    ([r("compile"), r("run", 1, stderr="main.cpp:3:7: runtime error: signed integer overflow")], "sanitizer_error", "ubsan"),
    ([r("compile"), r("run", -6, stderr="main: main.cpp:9: int main(): Assertion `candidate(1) == 2' failed.")], "failed_test", "assertion"),
    ([r("compile"), r("run", -6, stderr="terminate called after throwing an instance of 'std::out_of_range'")], "failed_test", "uncaught_exception"),
    ([r("compile"), r("run", -11)], "failed_test", "signal_11"),
    ([r("compile"), r("run", 3)], "failed_test", "exit_3"),
    ([r("compile"), r("run")], "pass", None),
])
def test_classify(steps, outcome, detail):
    o = classify(steps)
    assert (o.outcome, o.detail) == (outcome, detail)


def test_warnings_are_counted_but_never_fail():
    o = classify([r("compile", stderr="a.cpp:1: warning: unused\na.cpp:2: warning: sign\n"), r("run")])
    assert (o.outcome, o.warnings) == ("pass", 2)


def test_standalone_diagnostic_does_not_affect_the_outcome():
    o = classify([r("syntax_check", 1, stderr="error: x"), r("compile"), r("run")])
    assert (o.outcome, o.standalone_compiles) == ("pass", False)
    assert classify([r("syntax_check"), r("compile"), r("run")]).standalone_compiles is True
    assert classify([r("compile"), r("run")]).standalone_compiles is None


def test_compile_error_log_keeps_the_head_and_run_log_keeps_the_tail():
    first = "main.cpp:1:1: error: 'Union_x' does not name a type\n"
    o = classify([r("compile", 1, stderr=first + "cascade\n" * 2000)])
    assert o.log.startswith(first) and len(o.log) == 4000
    o = classify([r("compile"), r("run", 1, stderr="head\n" + "x" * 5000 + "END")])
    assert o.log.endswith("END") and "head" not in o.log


class FakeSandbox:
    def __init__(self, results):
        self.results, self.calls = results, []

    def run(self, files, steps, collect=()):
        self.calls.append((files, steps))
        return SandboxResult(self.results, {})


def test_evaluate_cpp_builds_the_expected_files_and_steps(cfg):
    sb = FakeSandbox([r("syntax_check", 1), r("compile"), r("run")])
    o = evaluate_cpp(sb, cfg, "TU", extra_flags=["-I/opt/include"], standalone="SA")
    (files, steps), = sb.calls
    assert files == {"main.cpp": "TU", "standalone.cpp": "SA"}
    assert [s.name for s in steps] == ["syntax_check", "compile", "run"]
    syntax, compile_, run = steps
    base = [cfg["cpp"]["compiler"], *cfg["cpp"]["flags"], "-I/opt/include"]
    assert compile_.argv == [*base, "main.cpp", "-o", "main"]
    assert "-fsyntax-only" in syntax.argv and "standalone.cpp" in syntax.argv
    assert syntax.stop_on_failure is False and compile_.stop_on_failure is True
    assert syntax.timeout_s == compile_.timeout_s == cfg["sandbox"]["timeouts_s"]["compile"]
    assert run.argv == ["./main"] and run.timeout_s == cfg["sandbox"]["timeouts_s"]["cpp_tests"]
    assert run.env == cfg["cpp"]["run_env"]
    assert (o.outcome, o.standalone_compiles) == ("pass", False)


def test_evaluate_cpp_without_standalone_and_with_failed_compile(cfg):
    sb = FakeSandbox([r("compile", 1, stderr="error: x")])
    o = evaluate_cpp(sb, cfg, "TU")
    (files, steps), = sb.calls
    assert files == {"main.cpp": "TU"} and [s.name for s in steps] == ["compile", "run"]
    assert (o.outcome, o.test_s, o.standalone_compiles) == ("compile_error", None, None)


H = cpp_harness("#include<assert.h>\n#include<bits/stdc++.h>\nlong f(long x) {\n",
                "}\nint main() {\n    auto candidate = ::f;\n    assert(candidate((1)) == (1));\n}\n")


@pytest.mark.sandbox
@pytest.mark.parametrize("generated, outcome, detail", [
    ("long f(long x) { return x; }", "pass", None),
    ("long f(long x) { std::vector<long> v{x}; return v[0]; }", "compile_error", None),   # harness includes come later
    ("long f(long x) { return x + 1; }", "failed_test", "assertion"),
    # use-after-free: an out-of-bounds read of new int[1] trips UBSan's object-size check before ASan, and
    # g++ 13 at -O1 forwards a plain store to the read after delete[], so read through a volatile pointer
    ("long f(long x) { int* p = new int[1]; p[0] = (int)x; delete[] p; volatile int* q = p; return q[0]; }",
     "sanitizer_error", "asan"),
    ("long f(long x) { volatile long spin = x; while (spin > 0) {} return x; }", "timeout", None),
    # leak: LeakSanitizer must still run with --cap-drop ALL and no-new-privileges
    ("long f(long x) { int* p = new int[4]; p[0] = (int)x; volatile int* q = p; return q[0]; }",
     "sanitizer_error", "lsan"),
])
def test_known_programs(sandbox, cfg, generated, outcome, detail):
    o = evaluate_cpp(sandbox, cfg, assemble(generated, H))
    assert (o.outcome, o.detail) == (outcome, detail)


@pytest.mark.sandbox
def test_undefined_behavior_with_passing_asserts_is_a_sanitizer_error(sandbox, cfg):
    # the overflowed value is returned so -O1 cannot drop it; f(1) wraps to INT_MIN, != 0, so the assert passes
    gen = "long f(long x) { int a = 2147483647; a += (int)x; return a != 0; }"
    o = evaluate_cpp(sandbox, cfg, assemble(gen, H))
    assert (o.outcome, o.detail) == ("sanitizer_error", "ubsan")


@pytest.mark.sandbox
def test_harness_reference_survives_using_namespace_std(sandbox, cfg):   # harness as corrected by Task 9
    gen = ("#include <algorithm>\n#include <vector>\nusing namespace std;\n"
           "long max_element(vector<long> l) { return *std::max_element(l.begin(), l.end()); }")
    harness = cpp_harness("#include<assert.h>\n#include<bits/stdc++.h>\nlong max_element(std::vector<long> l) {\n",
        "}\nint main() {\n    auto candidate = ::max_element;\n"
        "    assert(candidate((std::vector<long>({(long)1, (long)3, (long)2}))) == (3));\n}\n")
    assert evaluate_cpp(sandbox, cfg, assemble(gen, harness)).outcome == "pass"


@pytest.mark.sandbox
def test_std_regex_compiles_under_the_file_size_limit(sandbox, cfg):
    # with -g, cc1plus's assembly for std::regex is ~26 MB; the main run's 16 MB RLIMIT_FSIZE killed it
    # ("File size limit exceeded"; report/notes.md, "Harness error: file size limit")
    gen = ("#include <regex>\n#include <string>\n"
           "bool text_match_wordz(std::string text) {\n"
           "    std::regex pattern(\"\\\\w*z.\\\\w*\");\n    return std::regex_search(text, pattern);\n}\n")
    harness = cpp_harness("#include<assert.h>\n#include<bits/stdc++.h>\nbool text_match_wordz(std::string text) {\n",
        "}\nint main() {\n    auto candidate = ::text_match_wordz;\n"
        "    assert(candidate((\"pythonz.\")) == (true));\n    assert(candidate((\"  lang  .\")) == (false));\n}\n")
    o = evaluate_cpp(sandbox, cfg, assemble(gen, harness))
    assert o.outcome == "pass", o.log
