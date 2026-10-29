"""`study dataset`: build the study's task set from the MultiPL-E tasks (design doc §4.1)."""

import csv
import json
from collections import Counter
from dataclasses import asdict, fields
from pathlib import Path

import yaml

from transpile_study.dataset.components.corrected_sets import entries_outside, load_reference_edits
from transpile_study.dataset.components.corrections import correct_task, write_corrections
from transpile_study.dataset.components.few_shot import build_few_shot, check_few_shot_cpp
from transpile_study.dataset.components.humaneval_x import load_humaneval_x
from transpile_study.dataset.components.selection import Exclusion, screen
from transpile_study.shared.config import load_config
from transpile_study.shared.control import StopFlag
from transpile_study.shared.parallel import run_parallel
from transpile_study.shared.python_tests import run_python_tests
from transpile_study.shared.sandbox.runner import Sandbox
from transpile_study.shared.tasks import Task, load_tasks, save_few_shot, save_tasks


def _write_exclusions(exclusions: list[Exclusion], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    names = [f.name for f in fields(Exclusion)]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=names)
        writer.writeheader()
        writer.writerows(asdict(e) for e in exclusions)


def _write_reference_check(tasks: list[Task], failed: dict[str, str], path: Path) -> None:
    """One row per task: the published reference's outcome, and `pass` where a corrected reference exists
    (`study dataset` stops before writing if a corrected reference fails)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["task_id", "reference_outcome", "reason", "reference_corrected_outcome"])
        writer.writerows([t.task_id, "fail" if t.task_id in failed else "pass", failed.get(t.task_id, ""),
                          "pass" if t.reference_python_corrected is not None else ""] for t in tasks)


def reference_failures(candidates: list[Task], check, workers: int, stop: StopFlag | None = None) -> dict[str, str]:
    """Criterion (b): task_id -> reason for each candidate whose reference fails its tests.

    Exits if stopped early, or if any candidate was not checked (its check raised).
    """
    checked: set[str] = set()
    failed: dict[str, str] = {}

    def record(task, outcome) -> None:
        checked.add(task.task_id)
        if not outcome.passed:
            failed[task.task_id] = f"reference fails its Python tests ({outcome.detail})"

    run_parallel(candidates, check, workers, record, stop)
    if stop and stop.is_set():
        raise SystemExit("stopped before every reference was checked; nothing written")
    unchecked = [t.task_id for t in candidates if t.task_id not in checked]
    if unchecked:
        raise SystemExit(f"reference check did not complete for {len(unchecked)} tasks: {unchecked}")
    return failed


def check_corrected(candidates: list[Task], check, workers: int, stop: StopFlag | None = None) -> None:
    """Runs check(task), which tests the task's corrected reference, on every candidate that has one. Exits
    naming each one that fails or was not checked, so nothing is written: the runs start from these (spec §3)."""
    corrected = [t for t in candidates if t.reference_python_corrected is not None]
    failed = reference_failures(corrected, check, workers, stop)
    if failed:
        raise SystemExit(f"corrected references fail their Python tests: {failed}")


def build_dataset(config_path: str, overrides: dict[str, str] | None = None, stop: StopFlag | None = None) -> None:
    cfg = load_config(config_path)
    ds = {**cfg["dataset"], **(overrides or {})}
    sandbox = Sandbox(cfg["sandbox"], label="dataset")

    corrected, corrections = [], []
    edits = load_reference_edits(Path(ds["reference_corrections"]))
    for task in load_tasks(ds["raw_dir"], edits):
        fixed, changes = correct_task(task)
        corrected.append(fixed)
        corrections += changes

    screened, exclusions = screen(corrected)
    spec = yaml.safe_load(Path(ds["few_shot_source"]).read_text(encoding="utf-8"))["tasks"]
    few_shot_ids = [s["task_id"] for s in spec]
    by_id = {t.task_id: t for t in corrected}
    missing = [i for i in few_shot_ids if i not in by_id or i not in {t.task_id for t in screened}]
    if missing:
        raise SystemExit(f"few-shot tasks missing or screened out: {missing}")
    exclusions += [Exclusion(i, "few_shot", "held out as a few-shot example") for i in few_shot_ids]
    candidates = [t for t in screened if t.task_id not in few_shot_ids]
    outside = entries_outside(edits, screened)   # the few-shot examples start from a corrected reference too (spec §3)
    if outside:
        raise SystemExit(f"reference corrections for tasks the study does not use: {outside}")
    hx_rows = load_humaneval_x(ds["raw_dir"])
    check_few_shot_cpp(Path(ds["few_shot_source"]), by_id, hx_rows)   # before the sandbox checks below

    def check(task):
        return run_python_tests(sandbox, cfg, task.reference_python, task.python_tests)

    # published references are recorded, not applied; the runs use the corrected reference where one exists (spec §3)
    failed = reference_failures(candidates, check, cfg["sandbox"]["dataset_workers"], stop)
    check_corrected(candidates, lambda t: run_python_tests(sandbox, cfg, t.reference_python_corrected, t.python_tests),
                    cfg["sandbox"]["dataset_workers"], stop)
    kept = candidates

    examples = build_few_shot(sandbox, cfg, Path(ds["few_shot_source"]), by_id, hx_rows)

    written = {t.task_id for t in kept} | set(few_shot_ids)
    written_corrections = [c for c in corrections if c.task_id in written]
    save_tasks(kept, Path(ds["tasks_file"]))
    save_few_shot(examples, Path(ds["few_shot_file"]))
    _write_exclusions(exclusions, Path(ds["exclusions_file"]))
    write_corrections(written_corrections, Path(ds["corrections_file"]))
    _write_reference_check(kept, failed, Path(ds["reference_check_file"]))
    summary = {
        "kept": dict(Counter(t.source for t in kept)),
        "excluded": dict(Counter(e.criterion for e in exclusions)),
        "reference_fails": len(failed),
        "reference_corrected": sum(t.reference_python_corrected is not None for t in kept),
        "corrections": dict(Counter(c.kind for c in written_corrections)),
        "prompts_corrected": len({c.task_id for c in written_corrections if c.field == "cpp_prompt"}),
    }
    Path(ds["summary_file"]).write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"kept {len(kept)} tasks; excluded {len(exclusions)}; wrote {ds['tasks_file']}")
