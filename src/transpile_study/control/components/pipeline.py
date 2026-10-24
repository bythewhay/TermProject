"""The steps `study start` walks: run → evaluate for each run, then analyze.

Every stage skips the work its records already hold, so resuming simply walks the steps again.
"""
from __future__ import annotations

import hashlib
import json
from collections.abc import Callable, Sequence
from functools import partial
from pathlib import Path

from transpile_study.control.components.state import read_state, update_state
from transpile_study.shared.config import load_config
from transpile_study.shared.control import StopFlag
from transpile_study.shared.git import SCRATCH_PREFIXES, frozen_changes, uncommitted_frozen
from transpile_study.shared.inference.server import llama_version
from transpile_study.shared.records import now_iso, run_path
from transpile_study.shared.sandbox.runner import Sandbox, SandboxError

FROZEN_PROVENANCE = {"image_id": "sandbox image", "llama_version": "llama version", "model_sha256": "model hash"}

Stage = Callable[[], str]   # returns "finished", "stopped", or Incomplete ("incomplete", evaluate only)


def config_sha256(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pipeline_steps(runs: Sequence[int]) -> list[str]:
    return [f"{stage}-{n}" for n in runs for stage in ("run", "evaluate")] + ["analyze"]


def run_pipeline(config_path: str, run_id: str, runs: Sequence[int], sample: str | None, limit: int | None,
                 stop: StopFlag, stages: dict[str, Stage] | None = None) -> str:
    """Walk the steps, recording each in control.json: "finished", or "stopped" when the stop flag was set
    (checked between steps; within a step, the stage finishes its step in flight) or a stage stopped.
    Before each step of a main run, SystemExit if its config or frozen paths changed (frozen_drift).
    SystemExit too when an evaluate step is incomplete (some evaluations failed), so analyze never runs
    on missing records; resuming retries them."""
    stages = stages or production_stages(config_path, run_id, runs, sample, limit, stop)
    for step in pipeline_steps(runs):
        if stop.is_set():
            return "stopped"
        if drift := frozen_drift(run_id, config_path):
            raise SystemExit(f"refusing to run {step} of run '{run_id}': {drift}")
        update_state(run_id, step=step)
        print(f"== {step} ({now_iso()})", flush=True)
        result = stages[step]()
        if result == "stopped":
            return "stopped"
        if result == "incomplete":
            raise SystemExit(f"{step}: {getattr(result, 'failed', 'some')} evaluations failed; resume to retry")
    return "finished"


def frozen_drift(run_id: str, config_path: str) -> str | None:
    """What changed since `study start` recorded a main run in control.json: its config, a commit touching
    FROZEN_PATHS, uncommitted changes there, or the sandbox image or llama binary of the run's first recorded
    session (provenance_drift). None if nothing did, and always for pilot-/debug- ids."""
    if run_id.startswith(SCRATCH_PREFIXES):
        return None
    state = read_state(run_id) or {}
    if config_sha256(config_path) != state.get("config_sha256"):
        return f"{config_path} changed since `study start`"
    if changed := frozen_changes(state.get("git_commit") or "(no commit recorded)"):
        return f"committed since `study start`: {' '.join(changed)}"
    if dirty := uncommitted_frozen():
        return f"uncommitted changes: {' '.join(dirty)}"
    return provenance_drift(run_id, config_path)


def current_provenance(config_path: str) -> dict[str, str]:
    """The sandbox image id and llama version a session started now would record."""
    cfg = load_config(config_path)
    return {"image_id": Sandbox(cfg["sandbox"]).image_id(),
            "llama_version": llama_version(str(Path(cfg["llama_bin"]).expanduser()))}


def provenance_drift(run_id: str, config_path: str) -> str | None:
    """How a later session in runs/<id>/manifest.json, or a session started now, differs from the run id's
    first session in its sandbox image, llama version or (recorded, hashed once) model hash. None before
    the first session; a clear message, never a skipped check, when the image cannot be described."""
    path = Path("runs") / run_id / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    sessions = sorted(((s, run) for run, entry in manifest.get("runs", {}).items() for s in entry.get("sessions", [])),
                      key=lambda pair: pair[0]["started_at"])
    if not sessions:
        return None
    first = sessions[0][0]
    for session, run in sessions[1:]:
        for field, what in FROZEN_PROVENANCE.items():
            if field in first and session.get(field) != first[field]:
                return (f"{what} changed since the run's first session ({first[field]}, "
                        f"run {run} recorded {session.get(field)})")
    try:
        now = current_provenance(config_path)
    except (SandboxError, OSError) as e:
        return f"cannot check the sandbox image and llama binary against the run's first session: {e}"
    for field, value in now.items():
        if field in first and value != first[field]:
            return f"{FROZEN_PROVENANCE[field]} changed since the run's first session ({first[field]}, now {value})"
    return None


def production_stages(config_path: str, run_id: str, runs: Sequence[int], sample: str | None, limit: int | None,
                      stop: StopFlag) -> dict[str, Stage]:
    """`study run`, `study evaluate` and `study analyze` for this run id; the analysis goes to results/<run_id>/."""
    from transpile_study.analysis import report
    from transpile_study.evaluate import stage
    from transpile_study.run import orchestrate

    def analyze() -> str:
        report.write_analysis(config_path, [run_path(run_id, n) for n in runs], Path("results") / run_id,
                              sample, limit)
        return "finished"

    stages: dict[str, Stage] = {"analyze": analyze}
    for n in runs:
        stages[f"run-{n}"] = partial(orchestrate.run_main, config_path, run_id, n, sample, limit, False, stop)
        stages[f"evaluate-{n}"] = partial(stage.evaluate_run, config_path, run_path(run_id, n), False, stop)
    return stages
