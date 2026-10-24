"""Rule-based Python -> C++ transpilation with py2many (conditions A and A-oracle)."""
from __future__ import annotations

from dataclasses import asdict, dataclass

from transpile_study.shared.extract import defines_function
from transpile_study.shared.records import TRANSPILE_KEY, now_iso
from transpile_study.shared.sandbox.runner import Sandbox, Step, StepResult

LOG_TAIL_CHARS = 4000


@dataclass(frozen=True)
class Transpile:
    status: str          # "ok" | "rejected"
    reason: str | None   # "timeout" | "crash" | "no_output" | "failed" | "no_target_function"
    code: str | None     # C++ when ok
    seconds: float
    log: str             # py2many stdout + stderr tail


def judge(output: str | None, step: StepResult, entry_point: str) -> tuple[str, str | None]:
    if step.timed_out:
        return "rejected", "timeout"
    if step.exit_code != 0:
        return "rejected", "crash"
    if output is None or not output.strip():
        return "rejected", "no_output"
    if output.strip() == "FAILED":      # py2many writes FAILED and exits 0 when it rejects input
        return "rejected", "failed"
    if not defines_function(output, "cpp", entry_point):   # py2many keeps Python names
        return "rejected", "no_target_function"
    return "ok", None


def transpile(sandbox: Sandbox, cfg: dict, python_code: str, entry_point: str) -> Transpile:
    step = Step(
        "py2many",
        ["py2many", *cfg["py2many"]["args"], "--outdir", "out", "solution.py"],
        cfg["sandbox"]["timeouts_s"]["transpile"],
    )
    result = sandbox.run({"solution.py": python_code}, [step], collect=["out/solution.cpp"])
    r = result.steps[0]
    output = result.files.get("out/solution.cpp")
    status, reason = judge(output, r, entry_point)
    return Transpile(status, reason, output if status == "ok" else None, r.seconds,
                     (r.stdout + r.stderr)[-LOG_TAIL_CHARS:])


def transpile_record(key: tuple[str, str, str | None, int], t: Transpile, started_at: str,
                     finished_at: str | None = None) -> dict:
    return {**dict(zip(TRANSPILE_KEY, key)), **asdict(t), "started_at": started_at,
            "finished_at": finished_at or now_iso()}
