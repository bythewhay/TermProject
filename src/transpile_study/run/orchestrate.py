"""`study run`: execute one run's generation units, one step at a time (plan: "What Runs Where").

The run's units (C0, S1, B-oracle and A-oracle) are walked in a fixed shuffled order, and each unit
runs its steps (LLM calls, RightTyper, py2many) to completion before the next one starts. Every step
appends one record to calls/annotations/transpiles.jsonl, so a stopped or crashed run resumes at the
first missing step. Compilation and tests happen afterwards, in `study evaluate`.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from collections.abc import Callable, Iterator
from contextlib import AbstractContextManager, ExitStack, contextmanager
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

import yaml

from transpile_study.run.components import py2many
from transpile_study.run.components.messages import extraction_name, few_shot_messages
from transpile_study.shared.control import StopFlag, gpu_lock
from transpile_study.shared.extract import extract_answer
from transpile_study.shared.inference.client import ChatResult, LlamaClient
from transpile_study.shared.inference.server import LlamaServer, gpu_snapshot, llama_version
from transpile_study.shared.prompts import LANGUAGE, build_messages, call_seed, load_template, user_prompt
from transpile_study.shared.records import JsonlLog, RunState, load_state, now_iso, run_path
from transpile_study.shared.righttyper import Annotation, annotation_record, prepare_input
from transpile_study.shared.sandbox.runner import Sandbox
from transpile_study.shared.tasks import Task, load_few_shot, load_selected_tasks
from transpile_study.shared.units import (
    STEP_TABLES, Unit, next_step, plan_units, step_key, step_table, unit_done, unit_order,
)

SCRATCH_PREFIXES = ("pilot-", "debug-")   # run ids that may start from uncommitted code
TRANSLATION_INPUT = {"B": "annotate:S1", "BO": "annotate:reference"}   # the step whose code B / B-oracle translate

Chat = Callable[..., ChatResult]   # chat(messages, *, thinking, sampling, max_tokens, seed)


@dataclass(frozen=True)
class Collaborators:
    """Everything a step does besides writing its record. RunExecutor builds the production versions
    from the config; tests pass fakes, so they need no GPU or Docker."""
    open_model: Callable[[], AbstractContextManager[Chat]]   # entered on the first LLM step, exited when execute() returns
    annotate: Callable[[str, Task], Annotation]              # Python -> translator input (RightTyper)
    transpile: Callable[[str, Task], py2many.Transpile]      # translator input -> py2many C++
    gpu: Callable[[], dict]                                  # GPU snapshot stored with each call
    now: Callable[[], str]                                   # started_at / finished_at


class RunExecutor:
    def __init__(self, config_path: str, run_id: str, run: int | None, stop: StopFlag | None = None,
                 collaborators: Collaborators | None = None):
        self.cfg = yaml.safe_load(Path(config_path).read_text(encoding="utf-8"))
        self.run_id = run_id
        self.run = 1 if run is None else run   # None: pilot-01's flat layout, run index 1
        self.run_dir = run_path(run_id, run)
        self.stop = stop or StopFlag()
        p = self.cfg["prompts"]
        self.system = load_template(p["system"])
        self.templates = {k: load_template(p[k]) for k in ("direct_cpp", "stage1_python", "translate_py_cpp")}
        uses_few_shot = any(conf["few_shot"] for conf in self.cfg["configurations"].values())
        self.few_shot = load_few_shot(self.cfg["dataset"]["few_shot_file"]) if uses_few_shot else []
        self.logs = {prefix: JsonlLog(self.run_dir / f"{table}.jsonl") for prefix, table in STEP_TABLES.items()}
        self.sandbox = Sandbox(self.cfg["sandbox"], label=run_id)
        self.collaborators = collaborators or self._production_collaborators()
        self._resources: ExitStack | None = None
        self._chat: Chat | None = None

    # ---- inputs ------------------------------------------------------------------------------

    @cached_property
    def model_cfg(self) -> dict:
        return yaml.safe_load((Path("configs/models") / f"{self.cfg['model']}.yaml").read_text(encoding="utf-8"))

    @property
    def model_path(self) -> str:
        return str(Path(self.model_cfg["path"]).expanduser())

    @property
    def llama_bin(self) -> str:
        return str(Path(self.cfg["llama_bin"]).expanduser())

    def select(self, sample: str | None, limit: int | None) -> list[Task]:
        """The curated tasks, optionally only those in a pilot's sample.json, then the first `limit`."""
        tasks_file = self.cfg["dataset"]["tasks_file"]
        tasks = load_selected_tasks(tasks_file)
        if sample:
            wanted = set(json.loads(Path(sample).read_text(encoding="utf-8"))["task_ids"])
            missing = sorted(wanted - {t.task_id for t in tasks})
            if missing:
                print(f"warning: {len(missing)} tasks of {sample} are not in {tasks_file}: {', '.join(missing)}")
            tasks = [t for t in tasks if t.task_id in wanted]
        return tasks[:limit] if limit else tasks

    # ---- execution ---------------------------------------------------------------------------

    def execute(self, tasks: list[Task]) -> str:
        """Run every unit to completion in the run's order: "finished", or "stopped" when the stop flag
        was set (checked between steps, so the step in flight is always recorded)."""
        by_id = {t.task_id: t for t in tasks}
        units = unit_order(plan_units(list(by_id), list(self.cfg["configurations"])), self.cfg["seed"], self.run)
        state = load_state(self.run_dir)
        done = sum(unit_done(u, state, self.run) for u in units)
        try:
            with ExitStack() as self._resources:
                for unit in units:
                    while (step := next_step(unit, state, self.run)) is not None:
                        if self.stop.is_set():
                            return "stopped"
                        record = self.run_step(unit, step, by_id[unit[0]], state)
                        self.logs[step.split(":")[0]].append(record)
                        step_table(state, step)[step_key(unit, step, self.run)] = record
                        done += unit_done(unit, state, self.run)
                        print(self._progress(done, len(units), unit, step, record), flush=True)
        finally:
            self._resources = self._chat = None   # the model (server, GPU lock) was released on leaving the stack
        return "finished"

    def run_step(self, unit: Unit, step: str, task: Task, state: RunState) -> dict:
        """Run one step and return its record, unwritten. A SandboxError propagates, so nothing is
        recorded and the step runs again on resume."""
        action, name = step.split(":")
        if action == "call":
            return self._call(unit, name, task, state)
        c = self.collaborators
        key = step_key(unit, step, self.run)
        if action == "annotate":
            code = task.reference_python if name == "reference" else self._earlier(state, unit, "call:S1")["code"]
            started_at = c.now()
            return annotation_record(key, c.annotate(code, task), started_at)
        if action == "transpile":
            code = self._earlier(state, unit, f"annotate:{name}")["code"]
            started_at = c.now()
            return py2many.transpile_record(key, c.transpile(code, task), started_at)
        raise ValueError(f"unknown step {step!r}")

    def _earlier(self, state: RunState, unit: Unit, step: str) -> dict:
        """The record of an earlier step of this unit (or the shared reference annotation)."""
        return step_table(state, step)[step_key(unit, step, self.run)]

    def _call(self, unit: Unit, kind: str, task: Task, state: RunState) -> dict:
        config = unit[2]
        conf = self.cfg["configurations"][config]
        source = self._earlier(state, unit, TRANSLATION_INPUT[kind]) if kind in TRANSLATION_INPUT else None
        python_code = source["code"] if source else None
        examples = few_shot_messages(self.templates, kind, self.few_shot) if conf["few_shot"] else []
        messages = build_messages(self.system, user_prompt(self.templates, task, kind, python_code), examples)
        thinking = conf["thinking"]
        seed = call_seed(task.task_id, kind, config, self.run)
        chat = self._model()
        c = self.collaborators
        started_at = c.now()
        result = chat(messages, thinking=thinking, sampling=self.cfg["sampling"]["thinking" if thinking else "non_thinking"],
                      max_tokens=self.cfg["max_tokens"], seed=seed)
        extraction = extract_answer(result.raw, LANGUAGE[kind], extraction_name(task, kind))
        return {
            "run": self.run, "task_id": task.task_id, "source": task.source, "kind": kind, "config": config,
            "thinking": thinking, "few_shot": conf["few_shot"], "seed": seed,
            "max_tokens": self.cfg["max_tokens"], "messages": messages,
            **result.to_dict(),
            "truncated": result.finish_reason == "length",
            "extraction": extraction.status, "code": extraction.code,
            "input_status": source["status"] if source else None,
            "input_sha256": hashlib.sha256(python_code.encode()).hexdigest() if source else None,
            "input_removed": source["removed"] if source else None,
            "gpu": c.gpu(),
            "started_at": started_at, "finished_at": c.now(),
        }

    def _model(self) -> Chat:
        """The model, opened on the run's first LLM step and kept until execute() returns."""
        if self._chat is None:
            self._chat = self._resources.enter_context(self.collaborators.open_model())
        return self._chat

    @staticmethod
    def _progress(done: int, total: int, unit: Unit, step: str, r: dict) -> str:
        task_id, _, config = unit
        if step.startswith("call:"):
            detail = (f"in={r['prompt_tokens']:5d} rsn={r['reasoning_tokens']:5d} out={r['output_tokens']:5d} "
                      f"{r['wall_s']:6.1f}s {r['finish_reason']:<6} {r['extraction']}")
        else:
            detail = f"{r['seconds']:6.1f}s {r['status']} {r['reason'] or ''}"
        return f"[{done:5d}/{total} units] {step:<19} {config or '-':<8} {task_id[:40]:<40} {detail}"

    # ---- production collaborators and manifest ----------------------------------------------

    def _production_collaborators(self) -> Collaborators:
        cfg, sandbox = self.cfg, self.sandbox
        return Collaborators(
            open_model=self._open_llama,
            annotate=lambda code, task: prepare_input(sandbox, cfg, code, task.python_tests, task.entry_point),
            transpile=lambda code, task: py2many.transpile(sandbox, cfg, code, task.entry_point),
            gpu=gpu_snapshot,
            now=now_iso,
        )

    @contextmanager
    def _open_llama(self) -> Iterator[Chat]:
        """Take the GPU lock, start the llama server, and record the loaded GPU in the manifest.
        Entered from execute()'s own thread, which outlives the server, as die-with-parent requires."""
        with gpu_lock(), LlamaServer(self.llama_bin, self.model_path, self.cfg["server"],
                                     self.run_dir / "server.log") as server:
            with self._manifest() as (_, entry):
                entry.setdefault("gpu_server_loaded", []).append(gpu_snapshot())
            client = LlamaClient(server.base_url)
            try:
                yield client.chat
            finally:
                client.close()

    @contextmanager
    def _manifest(self) -> Iterator[tuple[dict, dict]]:
        """runs/<run_id>/manifest.json and this run's entry in it; saved on exit."""
        path = Path("runs") / self.run_id / "manifest.json"
        manifest = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        yield manifest, manifest.setdefault("runs", {}).setdefault(str(self.run), {})
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    def write_manifest(self) -> None:
        """Record this session (a start or a resume) of the run; the model is hashed once per run id."""
        provenance = {
            "sandbox": self.sandbox.describe(),   # first, so an unreachable Docker fails before the long hash
            "git_commit": git_commit(),
            "config": self.cfg,
            "model": {**self.model_cfg, "resolved_path": self.model_path},
            "llama_version": llama_version(self.llama_bin),
            "gpu_idle": gpu_snapshot(),
        }
        with self._manifest() as (manifest, entry):
            if "model_sha256" not in manifest:
                print(f"hashing {self.model_path} ...", flush=True)
                manifest["model_sha256"] = file_sha256(self.model_path)
            record_session(entry, provenance, now_iso())


def record_session(entry: dict, provenance: dict, started_at: str) -> None:
    """Add one session to a run's manifest entry. The entry keeps its first session's provenance;
    every session appends its start time and git commit, so a resume from another commit shows."""
    for field, value in {"started_at": started_at, **provenance}.items():
        entry.setdefault(field, value)
    entry.setdefault("sessions", []).append({"started_at": started_at, "git_commit": provenance["git_commit"]})


def file_sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            h.update(chunk)
    return h.hexdigest()


def tree_dirty() -> bool:
    """Uncommitted changes outside runs/ and results/, whose outputs are committed as runs finish."""
    r = subprocess.run(["git", "status", "--porcelain", "--", ".", ":!runs", ":!results"],
                       capture_output=True, text=True, check=False)
    if r.returncode != 0:
        raise SystemExit(f"git status failed: {r.stderr.strip()}")
    return bool(r.stdout.strip())


def git_commit() -> str:
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=False).stdout.strip()
    return commit + ("-dirty" if tree_dirty() else "")


def require_clean_tree(run_id: str, allow_dirty: bool) -> None:
    """A main run starts only from committed code, so its records match a commit."""
    if allow_dirty or run_id.startswith(SCRATCH_PREFIXES):
        return
    if tree_dirty():
        raise SystemExit(f"refusing to start run '{run_id}': uncommitted changes outside runs/ and results/ "
                         "(commit them, or pass --allow-dirty)")


def run_main(config_path: str, run_id: str, run: int | None, sample: str | None, limit: int | None,
             allow_dirty: bool, stop: StopFlag | None = None) -> str:
    """Execute one run: "finished" or "stopped". The caller holds run_lock (`study run`, `study start`)."""
    require_clean_tree(run_id, allow_dirty)
    executor = RunExecutor(config_path, run_id, run, stop)
    tasks = executor.select(sample, limit)
    executor.write_manifest()
    print(f"run dir: {executor.run_dir}  tasks: {len(tasks)}", flush=True)
    return executor.execute(tasks)
