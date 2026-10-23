"""Run a candidate's Python against a task's unit tests in the sandbox."""

from dataclasses import dataclass

from transpile_study.shared.sandbox.runner import Sandbox, Step

LOG_TAIL_CHARS = 4000


@dataclass(frozen=True)
class PythonOutcome:
    passed: bool
    detail: str | None  # None | "timeout" | "exit_<n>"
    seconds: float
    log: str            # stderr tail


def python_program(code: str, python_tests: str) -> str:
    return f"{code}\n\n\n{python_tests}\n\n\ntest_check()\n"


def run_python_tests(sandbox: Sandbox, cfg: dict, code: str, python_tests: str) -> PythonOutcome:
    step = Step("python_tests", ["python3", "program.py"], cfg["sandbox"]["timeouts_s"]["python_tests"])
    r = sandbox.run({"program.py": python_program(code, python_tests)}, [step]).steps[0]
    log = r.stderr[-LOG_TAIL_CHARS:]
    if r.timed_out:
        return PythonOutcome(False, "timeout", r.seconds, log)
    if r.exit_code != 0:
        return PythonOutcome(False, f"exit_{r.exit_code}", r.seconds, log)
    return PythonOutcome(True, None, r.seconds, log)
