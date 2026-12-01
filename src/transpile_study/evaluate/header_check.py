"""`study header-check`: a sensitivity check, not part of the scoring track. Every program in a run that
failed to compile is compiled and tested again with `#include <bits/stdc++.h>` first, so a missing standard
header cannot fail it. Records go to header_check.jsonl beside evals.jsonl, which is never touched;
`study analyze --header-fix` lays them over the run's own evaluations.
"""
from __future__ import annotations

import random
from pathlib import Path

import yaml

from transpile_study.evaluate.components.inputs import eval_input, eval_record
from transpile_study.shared.control import Incomplete, StopFlag
from transpile_study.shared.cpp import evaluate_cpp, with_header
from transpile_study.shared.parallel import run_parallel
from transpile_study.shared.records import (
    EVAL_KEY,
    HEADER_CHECK_FILE,
    JsonlLog,
    by_key,
    eval_history,
    failed_on_harness_error,
    load_state,
    now_iso,
    run_id_of,
)
from transpile_study.shared.sandbox.runner import Sandbox, retry_sandbox
from transpile_study.shared.tasks import load_selected_tasks


def header_check_run(config_path: str, path: Path, workers: int | None = None, stop: StopFlag | None = None,
                     sandbox: Sandbox | None = None, harness_errors_only: bool = False) -> str:
    """Recompile each compile_error key not yet in header_check.jsonl: "finished", "stopped" or Incomplete.
    With `harness_errors_only`, recompile instead just the keys whose latest check failed on a harness error
    (records.HARNESS_ERRORS), whatever their evaluation now says; the new records are appended and supersede
    the old ones."""
    path = Path(path)
    cfg = yaml.safe_load(Path(config_path).read_text(encoding="utf-8"))
    state = load_state(path)
    tasks = {t.task_id: t for t in load_selected_tasks(cfg["dataset"]["tasks_file"])}
    log = JsonlLog(path / HEADER_CHECK_FILE)
    checked = by_key(log.records(), EVAL_KEY)
    if harness_errors_only:
        candidates = {k: rec for k, rec in checked.items() if failed_on_harness_error(rec)}
    else:
        candidates = {k: rec for k, rec in eval_history(path, state.evals)[0].items()
                      if rec.get("outcome") == "compile_error" and k not in checked}
    keys = []
    for key, rec in sorted(candidates.items(), key=lambda kv: tuple(map(str, kv[0]))):
        if key[0] not in tasks:
            continue
        if eval_input(key, tasks[key[0]], state, cfg).tu is None:   # failed in the adapter, before compiling
            continue
        keys.append(key)
    if not keys:
        print("nothing to check")
        return "finished"
    random.Random(f"{cfg['seed']}|header-check").shuffle(keys)
    sandbox = sandbox or Sandbox(cfg["sandbox"], label=f"{run_id_of(path)}-header-check")

    def check(key: tuple) -> dict:
        inp = eval_input(key, tasks[key[0]], state, cfg)
        tu = with_header(inp.tu)

        def attempt():
            started = now_iso()
            return started, evaluate_cpp(sandbox, cfg, tu, inp.extra_flags, None)

        started, outcome = retry_sandbox(attempt, " ".join(map(str, key)))
        rec = eval_record(key, inp, outcome, started)
        rec["header_fix"] = True
        return rec

    done = 0

    def record(key: tuple, rec: dict) -> None:
        nonlocal done
        log.append(rec)
        done += 1
        print(f"[{done}/{len(keys)}] {' '.join(str(k) for k in key)}: {rec['outcome']}", flush=True)

    unstarted = run_parallel(keys, check, workers or cfg["sandbox"]["evaluate_workers"], record, stop)
    failed = len(keys) - done - unstarted
    if unstarted:
        return "stopped"
    return Incomplete(failed) if failed else "finished"
