"""`study evaluate`: compile and test each run's generated programs, one record per (task, condition, config, run).

Failures are assigned to the first step they reach: truncation, extraction, transpiler rejection,
compilation error, sanitizer error, timeout, failed test. Programs run one at a time by default
(sandbox.evaluate_workers: 1) so the charged compile times are uncontended.
"""
from __future__ import annotations

import random
from datetime import datetime
from pathlib import Path

import yaml

from transpile_study.evaluate.components.inputs import eval_input, eval_record
from transpile_study.shared.control import Incomplete, StopFlag
from transpile_study.shared.cpp import CppOutcome, evaluate_cpp
from transpile_study.shared.parallel import run_parallel
from transpile_study.shared.python_tests import PythonOutcome, run_python_tests
from transpile_study.shared.records import (
    JsonlLog,
    eval_history,
    eval_keys,
    failed_on_harness_error,
    load_state,
    now_iso,
    run_id_of,
)
from transpile_study.shared.sandbox.runner import Sandbox, retry_sandbox
from transpile_study.shared.tasks import load_selected_tasks


def archive_evals(path: Path) -> Path | None:
    old = path / "evals.jsonl"
    if not old.exists():
        return None
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S%f")
    new = path / f"evals.{stamp}.jsonl"
    while new.exists():
        stamp += "x"
        new = path / f"evals.{stamp}.jsonl"
    old.rename(new)
    return new


def evaluate_run(config_path: str, path: Path, redo: bool = False, stop: StopFlag | None = None,
                 sandbox: Sandbox | None = None, harness_errors_only: bool = False) -> str:
    """Evaluate every unevaluated key of the run in `path`: "finished", "stopped", or Incomplete (equal to
    "incomplete") when some keys failed and stay unrecorded. A SandboxError is retried (retry_sandbox)
    before it counts as a failure. With `harness_errors_only`, evaluate again just the keys whose latest
    record failed on a harness error (records.HARNESS_ERRORS, e.g. the 16 MB file size limit), appending
    the new records (redo: true) to evals.jsonl, where they supersede the old ones."""
    if redo and harness_errors_only:
        raise ValueError("redo re-evaluates everything; harness_errors_only re-evaluates a few keys")
    path = Path(path)
    cfg = yaml.safe_load(Path(config_path).read_text(encoding="utf-8"))
    if redo and (archived := archive_evals(path)):
        print(f"archived {archived.name}")
    state = load_state(path)
    tasks = {t.task_id: t for t in load_selected_tasks(cfg["dataset"]["tasks_file"])}
    if harness_errors_only:
        latest, _ = eval_history(path, state.evals)
        keys, warns = [k for k, rec in latest.items() if k[0] in tasks and failed_on_harness_error(rec)], []
        redo = True
    else:
        keys, warns = eval_keys(state, tasks)
    for w in warns:
        print(f"warning: {w}")
    if not keys:
        print("nothing to evaluate")
        return "finished"
    random.Random(f"{cfg['seed']}|evaluate").shuffle(keys)
    sandbox = sandbox or Sandbox(cfg["sandbox"], label=run_id_of(path))
    log = JsonlLog(path / "evals.jsonl")

    def evaluate(key: tuple) -> dict:
        task = tasks[key[0]]
        inp = eval_input(key, task, state, cfg)

        def attempt() -> tuple[str, CppOutcome | PythonOutcome | None]:
            started = now_iso()   # of the attempt that is recorded
            if inp.early is not None:
                return started, None
            if inp.python_code is not None:
                return started, run_python_tests(sandbox, cfg, inp.python_code, task.python_tests)
            return started, evaluate_cpp(sandbox, cfg, inp.tu, inp.extra_flags, inp.standalone)

        started, outcome = retry_sandbox(attempt, " ".join(map(str, key)))
        rec = eval_record(key, inp, outcome, started)
        rec["redo"] = redo
        return rec

    done = 0

    def record(key: tuple, rec: dict) -> None:
        nonlocal done
        log.append(rec)
        done += 1
        print(f"[{done}/{len(keys)}] {' '.join(str(k) for k in key)}: {rec['outcome']}", flush=True)

    unstarted = run_parallel(keys, evaluate, cfg["sandbox"]["evaluate_workers"], record, stop)
    failed = len(keys) - done - unstarted
    if failed:
        print(f"{failed} evaluations failed and stay unrecorded (errors above); rerun to retry them", flush=True)
    if unstarted:
        return "stopped"
    return Incomplete(failed) if failed else "finished"
