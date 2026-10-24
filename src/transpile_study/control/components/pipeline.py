"""The steps `study start` walks: run → evaluate for each run, then analyze.

Every stage skips the work its records already hold, so resuming simply walks the steps again.
"""
from __future__ import annotations

from collections.abc import Callable, Sequence
from functools import partial
from pathlib import Path

from transpile_study.control.components.state import update_state
from transpile_study.shared.control import StopFlag
from transpile_study.shared.records import now_iso, run_path

Stage = Callable[[], str]   # returns "finished" or "stopped"


def pipeline_steps(runs: Sequence[int]) -> list[str]:
    return [f"{stage}-{n}" for n in runs for stage in ("run", "evaluate")] + ["analyze"]


def run_pipeline(config_path: str, run_id: str, runs: Sequence[int], sample: str | None, limit: int | None,
                 stop: StopFlag, stages: dict[str, Stage] | None = None) -> str:
    """Walk the steps, recording each in control.json: "finished", or "stopped" when the stop flag was set
    (checked between steps; within a step, the stage finishes its step in flight) or a stage stopped."""
    stages = stages or production_stages(config_path, run_id, runs, sample, limit, stop)
    for step in pipeline_steps(runs):
        if stop.is_set():
            return "stopped"
        update_state(run_id, step=step)
        print(f"== {step} ({now_iso()})", flush=True)
        if stages[step]() == "stopped":
            return "stopped"
    return "finished"


def production_stages(config_path: str, run_id: str, runs: Sequence[int], sample: str | None, limit: int | None,
                      stop: StopFlag) -> dict[str, Stage]:
    """`study run`, `study evaluate` and `study analyze` for this run id; the analysis goes to results/<run_id>/."""
    from transpile_study.analysis import report
    from transpile_study.evaluate import stage
    from transpile_study.run import orchestrate

    def analyze() -> str:
        report.write_analysis(config_path, [run_path(run_id, n) for n in runs], Path("results") / run_id)
        return "finished"

    stages: dict[str, Stage] = {"analyze": analyze}
    for n in runs:
        stages[f"run-{n}"] = partial(orchestrate.run_main, config_path, run_id, n, sample, limit, False, stop)
        stages[f"evaluate-{n}"] = partial(stage.evaluate_run, config_path, run_path(run_id, n), False, stop)
    return stages
