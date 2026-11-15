"""Compile and test generated C++ in the sandbox, and classify how it failed."""

from collections.abc import Sequence
from dataclasses import dataclass

from transpile_study.shared.sandbox.runner import Sandbox, Step, StepResult

LOG_TAIL_CHARS = 4000


@dataclass(frozen=True)
class CppOutcome:
    outcome: str        # "pass" | "compile_error" | "sanitizer_error" | "timeout" | "failed_test"
    detail: str | None  # compile_timeout | asan | lsan | ubsan | assertion | uncaught_exception | exit_<n> | signal_<n> | adapter:<reason>
    compile_s: float
    test_s: float | None
    warnings: int                     # "warning:" lines in compiler stderr
    standalone_compiles: bool | None  # adapter diagnostic; None when not requested
    log: str                          # compiler stderr (head) if compilation failed, else test stderr (tail)


def cpp_harness(cpp_prompt: str, cpp_tests: str) -> str:
    """The prompt's #include lines followed by the tests without their leading "}"."""
    includes = [ln for ln in cpp_prompt.splitlines() if ln.lstrip().startswith("#include")]
    tests = cpp_tests.lstrip()
    if tests.startswith("}"):
        tests = tests[1:].lstrip("\r\n")
    return "".join(ln + "\n" for ln in includes) + tests


# The header-check sensitivity run (`study header-check`) puts this before a program that failed to compile,
# so a missing standard header can no longer fail it. C0's prompts already carry the same line.
HEADER_FIX = "#include <bits/stdc++.h>\n"


def with_header(tu: str) -> str:
    return HEADER_FIX + tu


def assemble(generated: str, harness: str) -> str:
    return generated.rstrip("\n") + "\n\n" + harness.rstrip("\n") + "\n"


def compile_step(cfg: dict, source: str, extra_flags: Sequence[str] = (), syntax_only: bool = False) -> Step:
    cpp = cfg["cpp"]
    argv = [cpp["compiler"], *cpp["flags"], *extra_flags]
    argv += ["-fsyntax-only", source] if syntax_only else [source, "-o", "main"]
    return Step("syntax_check" if syntax_only else "compile", argv, cfg["sandbox"]["timeouts_s"]["compile"],
                stop_on_failure=not syntax_only)


def _tail(text: str) -> str:
    return text[-LOG_TAIL_CHARS:]


def _head(text: str) -> str:
    return text[:LOG_TAIL_CHARS]   # first errors matter for compile failures; later ones are cascade


def classify(steps: list[StepResult]) -> CppOutcome:
    by_name = {s.name: s for s in steps}
    compile_ = by_name["compile"]
    run = by_name.get("run")
    syntax = by_name.get("syntax_check")
    standalone = None if syntax is None else (not syntax.timed_out and syntax.exit_code == 0)
    warnings = sum(1 for ln in compile_.stderr.splitlines() if "warning:" in ln)

    def outcome(kind: str, detail: str | None = None) -> CppOutcome:
        failed_compile = kind == "compile_error"
        return CppOutcome(kind, detail, compile_.seconds, run.seconds if run else None, warnings, standalone,
                          _head(compile_.stderr) if failed_compile else _tail(run.stderr if run else ""))

    if compile_.timed_out:
        return outcome("compile_error", "compile_timeout")
    if compile_.exit_code != 0 or run is None:
        return outcome("compile_error")
    if run.timed_out:
        return outcome("timeout")
    for marker, detail in (("ERROR: LeakSanitizer", "lsan"), ("ERROR: AddressSanitizer", "asan"),
                           ("runtime error:", "ubsan")):
        if marker in run.stderr:
            return outcome("sanitizer_error", detail)
    if run.exit_code != 0:
        if "Assertion" in run.stderr and "failed" in run.stderr:
            return outcome("failed_test", "assertion")
        if "terminate called" in run.stderr:
            return outcome("failed_test", "uncaught_exception")
        code = run.exit_code
        return outcome("failed_test", f"signal_{-code}" if code < 0 else f"exit_{code}")
    return outcome("pass")


def evaluate_cpp(sandbox: Sandbox, cfg: dict, tu: str, extra_flags: Sequence[str] = (),
                 standalone: str | None = None) -> CppOutcome:
    files = {"main.cpp": tu}
    steps = []
    if standalone is not None:
        files["standalone.cpp"] = standalone
        steps.append(compile_step(cfg, "standalone.cpp", extra_flags, syntax_only=True))
    steps.append(compile_step(cfg, "main.cpp", extra_flags))
    steps.append(Step("run", ["./main"], cfg["sandbox"]["timeouts_s"]["cpp_tests"], env=dict(cfg["cpp"]["run_env"])))
    return classify(sandbox.run(files, steps).steps)
