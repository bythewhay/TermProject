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

from transpile_study.evaluate.components.inputs import eval_input, eval_keys, eval_record
from transpile_study.shared.control import StopFlag
from transpile_study.shared.cpp import evaluate_cpp
from transpile_study.shared.parallel import run_parallel
from transpile_study.shared.python_tests import run_python_tests
from transpile_study.shared.records import JsonlLog, load_state, now_iso, run_id_of
from transpile_study.shared.sandbox.runner import Sandbox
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
                 sandbox: Sandbox | None = None) -> str:
    """Evaluate every unevaluated key of the run in `path`: "finished" or "stopped"."""
    path = Path(path)
    cfg = yaml.safe_load(Path(config_path).read_text(encoding="utf-8"))
    if redo and (archived := archive_evals(path)):
        print(f"archived {archived.name}")
    state = load_state(path)
    tasks = {t.task_id: t for t in load_selected_tasks(cfg["dataset"]["tasks_file"])}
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
        inp = eval_input(key, tasks[key[0]], state, cfg)
        started = now_iso()
        outcome = None
        if inp.early is None and inp.python_code is not None:
            outcome = run_python_tests(sandbox, cfg, inp.python_code, tasks[key[0]].python_tests)
        elif inp.early is None:
            outcome = evaluate_cpp(sandbox, cfg, inp.tu, inp.extra_flags, inp.standalone)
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
        print(f"{failed} items failed (e.g. sandbox errors) and stay unrecorded; rerun to retry them")
    return "stopped" if unstarted else "finished"
