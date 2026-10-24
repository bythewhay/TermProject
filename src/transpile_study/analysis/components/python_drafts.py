"""Python-draft tables for `study analyze` (design_doc.md §6.3): rates, token shares, within-task comparison."""
from __future__ import annotations

from collections import defaultdict
from collections.abc import Sequence
from pathlib import Path
from statistics import mean

from transpile_study.shared.records import JsonlLog

QUESTION = {"C0": "RQ1", "B": "RQ2", "BO": "RQ2"}
CONDITION = {"C0": "C0", "B": "B", "BO": "B_oracle"}   # call kind -> attempt condition
KIND_ORDER = ("C0", "B", "BO")


def load_detections(paths: Sequence[Path]) -> list[dict]:
    return [r for p in paths for r in JsonlLog(Path(p) / "detections.jsonl").records()]


def has_detections(paths: Sequence[Path]) -> bool:
    return any((Path(p) / "detections.jsonl").exists() for p in paths)


def draft_tables(paths: Sequence[Path], attempts: Sequence) -> tuple[list[list], list[list]]:
    """(rate table, within-task table), each a list of rows with the header first."""
    detections = load_detections(paths)
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for d in detections:
        groups[(d["kind"], d["config"])].append(d)
    keys = sorted(groups, key=lambda k: (KIND_ORDER.index(k[0]) if k[0] in KIND_ORDER else len(KIND_ORDER), str(k[1])))

    rate = [["question", "kind", "config", "traces", "drafted", "draft_rate",
             "draft_tokens", "reasoning_tokens", "token_share"]]
    for kind, config in keys:
        ds = groups[(kind, config)]
        drafted = sum(d["has_draft"] for d in ds)
        draft_tokens = sum(d["draft_tokens"] for d in ds)
        reasoning = sum(d["reasoning_tokens"] for d in ds)
        rate.append([QUESTION.get(kind, ""), kind, config, len(ds), drafted, drafted / len(ds),
                     draft_tokens, reasoning, draft_tokens / reasoning if reasoning else None])

    passed = {(a.task_id, a.condition, a.config, a.run): a.passed for a in attempts}
    within = [["kind", "config", "tasks", "tokens_drafted", "tokens_not_drafted", "pass_drafted", "pass_not_drafted"]]
    for kind, config in keys:
        by_task: dict[str, dict[bool, list[dict]]] = defaultdict(lambda: {True: [], False: []})
        for d in groups[(kind, config)]:
            by_task[d["task_id"]][bool(d["has_draft"])].append(d)
        tokens = {True: [], False: []}
        passes = {True: [], False: []}
        tasks = 0
        for task_id, split in by_task.items():
            if not (split[True] and split[False]):
                continue
            tasks += 1
            for flag, ds in split.items():
                tokens[flag].append(mean(d["reasoning_tokens"] for d in ds))
                results = [passed[k] for d in ds if (k := (task_id, CONDITION.get(kind), config, d["run"])) in passed]
                passes[flag].append(mean(results) if results else None)
        if not tasks:
            continue

        def avg(values):
            values = [v for v in values if v is not None]
            return mean(values) if values else None

        within.append([kind, config, tasks, avg(tokens[True]), avg(tokens[False]), avg(passes[True]), avg(passes[False])])
    return rate, within
