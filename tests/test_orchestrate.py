import hashlib
import itertools
import json
import re
import subprocess
from contextlib import contextmanager
from dataclasses import asdict, replace
from pathlib import Path

import pytest
import yaml

from transpile_study.run.components.messages import extraction_name, few_shot_messages
from transpile_study.run.components.py2many import Transpile
from transpile_study.run import orchestrate
from transpile_study.run.orchestrate import Collaborators, RunExecutor, require_clean_tree, run_main
from transpile_study.shared.control import StopFlag
from transpile_study.shared.inference.client import ChatResult
from transpile_study.shared.prompts import call_seed, load_template, user_prompt
from transpile_study.shared.records import (
    ANNOTATION_KEY, CALL_KEY, TRANSPILE_KEY, JsonlLog, by_key, load_state, run_path,
)
from transpile_study.shared.righttyper import Annotation
from transpile_study.shared.sandbox.runner import SandboxError
from transpile_study.shared.tasks import FewShotExample, Task
from transpile_study.shared.units import STEPS, plan_units, unit_order

REPO = Path(__file__).resolve().parents[1]
TEMPLATES = {k: load_template(REPO / "prompts" / f"{k}.txt") for k in ("direct_cpp", "stage1_python", "translate_py_cpp")}
SEED = yaml.safe_load((REPO / "configs" / "experiment.yaml").read_text())["seed"]

S1_CODE = "def f(x: int) -> int:\n    return x"
REFERENCE = "def f(x: int) -> int:\n    return 0 + x\n"
# One block per language, so the same answer extracts for every call type.
ANSWER = f"```python\n{S1_CODE}\n```\n\n```cpp\nint f(int x) {{ return x; }}\n```"
EXAMPLE = FewShotExample(
    task_id="ex", cpp_prompt="#include <vector>\nint g(int y) {\n", python_prompt="def g(y: int) -> int:\n",
    cpp_signature="int g(int y)", python="def g(y: int) -> int:\n    return y + 1\n",
    cpp="#include <vector>\nint g(int y) { return y + 1; }",
)
# HumanEval_23_strlen: the only task whose C++ name differs from its Python name.
STRLEN_ANSWER = ("```python\ndef strlen(string: str) -> int:\n    return len(string)\n```\n\n"
                 "```cpp\nlong string_length(std::string string) {\n    return string.size();\n}\n```")


def task(task_id: str, entry_point: str = "f", cpp_name: str = "f") -> Task:
    return Task(
        task_id=task_id, source="humaneval", entry_point=entry_point,
        cpp_prompt=f"#include <string>\nint {cpp_name}(int x) {{\n", cpp_signature=f"int {cpp_name}(int x)",
        cpp_tests="", python_prompt=f"def {entry_point}(x: int) -> int:\n", reference_python=REFERENCE,
        python_tests="def check(candidate):\n    assert candidate(1) == 1\n", cpp_name=cpp_name,
    )


class LoggingExecutor(RunExecutor):
    """Records (unit, step) in execution order."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.log = []

    def run_step(self, unit, step, task, state):
        self.log.append((unit, step))
        return super().run_step(unit, step, task, state)


class FakeRun:
    """A RunExecutor with fake model, sandbox and clock, working in a temporary directory."""

    def __init__(self, root: Path):
        self.root = root
        self.models_opened = 0
        self.in_flight: list[str] = []        # the clock's reading during each chat
        self.annotated: list[str] = []        # code given to annotate
        self.transpiled: list[str] = []       # code given to transpile
        self.ticks = itertools.count()
        self.stop = StopFlag()
        self.stop_during = None               # predicate on a call's user prompt: set the stop flag during it
        self.annotate_errors: list = []       # raised by the next annotates, one each
        self.status = None                    # what the last execute returned
        self.answer = ANSWER                  # every chat's raw response

    def now(self) -> str:
        return f"t{next(self.ticks):06d}"

    @contextmanager
    def open_model(self):
        self.models_opened += 1
        yield self.chat

    def chat(self, messages, *, thinking, sampling, max_tokens, seed):
        if self.stop_during and self.stop_during(messages[-1]["content"]):
            self.stop.set()
        self.in_flight.append(self.now())
        return ChatResult(raw=self.answer, finish_reason="stop", prompt_tokens=100, completion_tokens=20,
                          reasoning_tokens=0, output_tokens=20, cached_tokens=0, prompt_ms=1.0,
                          predicted_ms=2.0, wall_s=0.01)

    def annotate(self, code, task):
        if self.annotate_errors:
            raise self.annotate_errors.pop(0)
        self.annotated.append(code)
        return Annotation("annotated", None, f"# annotated\n{code}", ["docstring"], 0, 0.5, 0, "")

    def transpile(self, code, task):
        self.transpiled.append(code)
        return Transpile("ok", None, "int f(int x) { return x; }", 0.25, "")

    def write_config(self, configs: list[str]) -> Path:
        cfg = yaml.safe_load((REPO / "configs" / "experiment.yaml").read_text())
        cfg["configurations"] = {c: cfg["configurations"][c] for c in configs}
        cfg.pop("llama_version")   # the fake model has no llama build to check
        cfg["prompts"] = {k: str(REPO / v) for k, v in cfg["prompts"].items()}
        cfg["dataset"]["few_shot_file"] = str(self.root / "fewshot.jsonl")
        (self.root / "fewshot.jsonl").write_text(json.dumps(asdict(EXAMPLE)) + "\n")
        path = self.root / "experiment.yaml"
        path.write_text(yaml.safe_dump(cfg))
        return path

    def make_executor(self, configs, run_id="main", run=1) -> LoggingExecutor:
        self.stop = StopFlag()
        collaborators = Collaborators(open_model=self.open_model, annotate=self.annotate, transpile=self.transpile,
                                      gpu=dict, now=self.now)
        return LoggingExecutor(str(self.write_config(configs)), run_id, run, self.stop, collaborators=collaborators)

    def execute_and_log(self, tasks, configs, run_id="main", run=1):
        """tasks: ids (a default task each) or Task objects."""
        executor = self.make_executor(configs, run_id, run)
        self.status = executor.execute([t if isinstance(t, Task) else task(t) for t in tasks])
        return executor.log

    def records(self, name, run_id="main", run=1):
        return JsonlLog(run_path(run_id, run) / f"{name}.jsonl").records()


@pytest.fixture
def fake_executor(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return FakeRun(tmp_path)


def unique_keys(fake, run_id="main", run=1):
    """Every record's key, asserting none repeats."""
    keys = []
    for name, fields in (("calls", CALL_KEY), ("annotations", ANNOTATION_KEY), ("transpiles", TRANSPILE_KEY)):
        records = fake.records(name, run_id, run)
        assert len(by_key(records, fields)) == len(records), f"duplicate keys in {name}"
        keys += [(name, *k) for k in by_key(records, fields)]
    return keys


def test_units_run_in_the_runs_shuffled_order(fake_executor):
    ids = ["t1", "t2", "t3"]
    planned = plan_units(ids, ["baseline"])
    for run in (1, 2):
        log = fake_executor.execute_and_log(tasks=ids, configs=["baseline"], run=run)
        assert list(dict.fromkeys(unit for unit, _ in log)) == unit_order(planned, SEED, run)
    assert unit_order(planned, SEED, 1) not in (planned, unit_order(planned, SEED, 2))   # the check can tell


def test_executes_each_unit_end_to_end_in_order(fake_executor):
    log = fake_executor.execute_and_log(tasks=["t1"], configs=["baseline"])   # [(unit, step), ...] in execution order
    assert [step for unit, step in log if unit == ("t1", "S1", "baseline")] == list(STEPS["S1"])
    runs_of_units = [unit for i, (unit, _) in enumerate(log) if i == 0 or log[i - 1][0] != unit]
    assert len(runs_of_units) == len(set(runs_of_units))   # each unit's steps are contiguous
    assert fake_executor.status == "finished"
    assert len(log) == len(unique_keys(fake_executor)) == 4 + 2 + 2   # 4 calls, 2 annotations, 2 transpiles


def test_progress_counts_units_another_units_step_finished(fake_executor, capsys):
    # with the calls already made (as for pilot-01), a BO unit's only missing step is annotate:reference,
    # which AO and every configuration's BO share, so one step finishes several units
    fake_executor.execute_and_log(tasks=["t1", "t2"], configs=["baseline", "thinking"])
    for name in ("annotations", "transpiles"):
        (run_path("main", 1) / f"{name}.jsonl").unlink()
    capsys.readouterr()
    fake_executor.execute_and_log(tasks=["t1", "t2"], configs=["baseline", "thinking"])
    lines = [ln for ln in capsys.readouterr().out.splitlines() if "units]" in ln]
    total = len(plan_units(["t1", "t2"], ["baseline", "thinking"]))
    assert lines[-1].startswith(f"[{total:5d}/{total} units]")


def test_stop_finishes_the_step_in_flight_then_returns(fake_executor):
    fake_executor.stop_during = lambda prompt: prompt.startswith("Complete the following Python")   # the S1 call
    log = fake_executor.execute_and_log(tasks=["t1", "t2"], configs=["baseline"])
    assert fake_executor.status == "stopped"
    assert log[-1][1] == "call:S1"
    assert fake_executor.records("calls")[-1]["kind"] == "S1"           # the step in flight was recorded
    assert len(unique_keys(fake_executor)) == len(log)                  # and nothing after it


def test_resume_continues_each_unit_at_its_first_missing_step(fake_executor):
    fake_executor.stop_during = lambda prompt: prompt.startswith("Complete the following Python")
    first = fake_executor.execute_and_log(tasks=["t1", "t2"], configs=["baseline", "thinking"])
    stopped_unit = first[-1][0]
    fake_executor.stop_during = None
    second = fake_executor.execute_and_log(tasks=["t1", "t2"], configs=["baseline", "thinking"])
    assert fake_executor.status == "finished"
    assert second[0] == (stopped_unit, "annotate:S1")
    keys = unique_keys(fake_executor)                                   # no step was repeated
    # per task and configuration: 4 calls, an S1 annotation and transpile; per task: the reference's two
    assert len(keys) == len(first) + len(second) == 2 * (2 * (4 + 1 + 1) + 2)


def test_no_server_when_every_call_exists(fake_executor):
    # pilot-01's flat layout: runs/pilot-01, run index 1, every LLM call already made.
    calls = JsonlLog(run_path("pilot-01", None) / "calls.jsonl")
    for kind, extra in (("C0", {}), ("S1", {"code": S1_CODE}), ("B", {}), ("BO", {})):
        calls.append({"run": 1, "task_id": "t1", "kind": kind, "config": "baseline", "truncated": False,
                      "extraction": "ok", **extra})
    log = fake_executor.execute_and_log(tasks=["t1"], configs=["baseline"], run_id="pilot-01", run=None)
    assert fake_executor.models_opened == 0
    assert sorted(step for _, step in log) == ["annotate:S1", "annotate:reference", "transpile:S1",
                                                "transpile:reference"]
    assert [r["run"] for r in fake_executor.records("annotations", "pilot-01", None)] == [1, 1]


def test_call_records_carry_their_input_and_timestamps(fake_executor):
    fake_executor.execute_and_log(tasks=["t1"], configs=["baseline"])
    calls = {r["kind"]: r for r in fake_executor.records("calls")}
    annotations = {r["input"]: r for r in fake_executor.records("annotations")}
    for kind, source in (("B", "S1"), ("BO", "reference")):
        code = annotations[source]["code"]
        assert calls[kind]["messages"][-1]["content"] == user_prompt(TEMPLATES, task("t1"), kind, code)
        assert calls[kind]["input_status"] == "annotated"
        assert calls[kind]["input_sha256"] == hashlib.sha256(code.encode()).hexdigest()
        assert calls[kind]["input_removed"] == ["docstring"]
    for kind in ("C0", "S1"):
        assert calls[kind]["input_status"] is None and calls[kind]["input_sha256"] is None
    for r, in_flight in zip(fake_executor.records("calls"), fake_executor.in_flight, strict=True):
        assert r["started_at"] < in_flight < r["finished_at"]
    for kind, r in calls.items():
        assert r["run"] == 1 and r["seed"] == call_seed("t1", kind, "baseline", 1)
        assert r["extraction"] == "ok" and r["truncated"] is False
    assert calls["S1"]["code"] == S1_CODE


def test_cpu_step_records_take_both_timestamps_from_the_executors_clock(fake_executor):
    fake_executor.execute_and_log(tasks=["t1"], configs=["baseline"])
    for name in ("annotations", "transpiles"):
        for r in fake_executor.records(name):
            assert r["started_at"].startswith("t") and r["finished_at"].startswith("t")   # FakeRun.now: t000000...
            assert r["started_at"] < r["finished_at"]


def test_executor_extracts_cpp_answers_by_the_cpp_name(fake_executor):
    fake_executor.answer = STRLEN_ANSWER
    strlen = task("HumanEval_23_strlen", entry_point="strlen", cpp_name="string_length")
    fake_executor.execute_and_log(tasks=[strlen], configs=["baseline"])
    calls = {r["kind"]: r for r in fake_executor.records("calls")}
    assert {kind: r["extraction"] for kind, r in calls.items()} == dict.fromkeys(("C0", "S1", "B", "BO"), "ok")
    assert calls["S1"]["code"].startswith("def strlen(")
    assert all(calls[kind]["code"].startswith("long string_length(") for kind in ("C0", "B", "BO"))


@pytest.mark.parametrize("pin, value, message", [
    ("sha256", "abc", "has sha256 f00, not the abc pinned"),
    ("llama_version", "version: 2", "reports 'version: 1', not the pinned 'version: 2'"),
])
def test_a_session_refuses_a_model_or_llama_build_that_differs_from_its_pin(fake_executor, monkeypatch, pin, value, message):
    monkeypatch.setattr(orchestrate, "git_commit", lambda: "aaa")
    monkeypatch.setattr(orchestrate, "llama_version", lambda llama_bin: "version: 1\nbuilt with clang")
    monkeypatch.setattr(orchestrate, "gpu_snapshot", dict)
    monkeypatch.setattr(orchestrate, "file_sha256", lambda path: "f00")
    executor = fake_executor.make_executor(["baseline"])
    executor.model_cfg = {"path": "model.gguf", "sha256": "f00"}
    executor.cfg["llama_version"] = "version: 1"
    executor.sandbox.describe = lambda: {"image_id": "img"}
    executor.write_manifest()   # both pins match
    (executor.model_cfg if pin == "sha256" else executor.cfg)[pin] = value
    with pytest.raises(SystemExit, match=re.escape(message)):
        executor.write_manifest()
    sessions = json.loads((fake_executor.root / "runs" / "main" / "manifest.json").read_text())["runs"]["1"]["sessions"]
    assert len(sessions) == 1   # the refused session is not recorded


def test_an_unknown_step_is_an_error(fake_executor):
    executor = fake_executor.make_executor(["baseline"])
    with pytest.raises(ValueError, match="unknown step"):
        executor.run_step(("t1", "C0", "baseline"), "evaluate:C0", task("t1"), load_state(executor.run_dir))


def test_a_resumed_run_keeps_its_first_provenance_and_lists_each_session(fake_executor, monkeypatch):
    commits, versions, hashes = iter(["aaa", "bbb-dirty"]), iter(["v1", "v2"]), []
    monkeypatch.setattr(orchestrate, "git_commit", lambda: next(commits))
    monkeypatch.setattr(orchestrate, "llama_version", lambda llama_bin: next(versions))
    monkeypatch.setattr(orchestrate, "gpu_snapshot", dict)
    monkeypatch.setattr(orchestrate, "file_sha256", lambda path: hashes.append(path) or "f00")
    images = iter(["img1", "img2"])
    for configs in (["baseline"], ["baseline", "thinking"]):   # the resume also runs under a changed config
        executor = fake_executor.make_executor(configs)
        executor.model_cfg = {"path": "model.gguf"}
        image = next(images)
        executor.sandbox.describe = lambda image=image: {"image_id": image}
        executor.write_manifest()
    manifest = json.loads((fake_executor.root / "runs" / "main" / "manifest.json").read_text())
    entry = manifest["runs"]["1"]
    assert (entry["git_commit"], entry["llama_version"]) == ("aaa", "v1")
    assert list(entry["config"]["configurations"]) == ["baseline"]
    assert [s["git_commit"] for s in entry["sessions"]] == ["aaa", "bbb-dirty"]
    assert entry["started_at"] == entry["sessions"][0]["started_at"]
    assert manifest["model_sha256"] == "f00" and len(hashes) == 2   # hashed every session
    # every session records what can change results besides the commit: the image, the llama binary, the model
    assert [(s["image_id"], s["llama_version"], s["model_sha256"]) for s in entry["sessions"]] == [
        ("img1", "v1", "f00"), ("img2", "v2", "f00")]


def test_the_oracles_start_from_the_corrected_reference(fake_executor):
    corrected = "def f(x: int) -> int:\n    return x  # corrected\n"
    fake_executor.execute_and_log(tasks=[replace(task("t1"), reference_python_corrected=corrected)], configs=["baseline"])
    assert sorted(fake_executor.annotated) == sorted([S1_CODE, corrected])


def test_cpu_steps_take_the_previous_steps_code(fake_executor):
    fake_executor.execute_and_log(tasks=["t1"], configs=["baseline"])
    assert sorted(fake_executor.annotated) == sorted([S1_CODE, REFERENCE])
    assert sorted(fake_executor.transpiled) == sorted([f"# annotated\n{S1_CODE}", f"# annotated\n{REFERENCE}"])


@pytest.fixture
def no_backoff(monkeypatch):
    from transpile_study.shared.sandbox import runner
    monkeypatch.setattr(runner.time, "sleep", lambda s: None)


def test_a_persistent_sandbox_failure_writes_nothing_and_the_step_runs_again_on_resume(fake_executor, no_backoff):
    fake_executor.annotate_errors = [SandboxError("container failed to start")] * 3
    with pytest.raises(SandboxError):
        fake_executor.execute_and_log(tasks=["t1"], configs=["baseline"])
    assert fake_executor.records("annotations") == [] and fake_executor.annotate_errors == []
    log = fake_executor.execute_and_log(tasks=["t1"], configs=["baseline"])
    assert log[0][1].startswith("annotate:")
    assert len(unique_keys(fake_executor)) == 8


def test_a_transient_sandbox_failure_is_retried_within_the_step(fake_executor, no_backoff):
    fake_executor.annotate_errors = [SandboxError("docker hiccup")]
    fake_executor.execute_and_log(tasks=["t1"], configs=["baseline"])
    assert fake_executor.status == "finished" and len(unique_keys(fake_executor)) == 8
    assert len(fake_executor.records("annotations")) == 2


def test_a_deterministic_failure_in_a_cpu_step_is_not_retried(fake_executor, no_backoff):
    fake_executor.annotate_errors = [ValueError("bug"), ValueError("bug")]
    with pytest.raises(ValueError):
        fake_executor.execute_and_log(tasks=["t1"], configs=["baseline"])
    assert len(fake_executor.annotate_errors) == 1   # raised once, not retried


def test_few_shot_configurations_send_the_examples(fake_executor):
    fake_executor.execute_and_log(tasks=["t1"], configs=["few-shot", "baseline"])
    for r in fake_executor.records("calls"):
        examples = few_shot_messages(TEMPLATES, r["kind"], [EXAMPLE]) if r["config"] == "few-shot" else []
        assert len(r["messages"]) == 2 + 2 * len(examples)
        assert [m["content"] for m in r["messages"][1:-1]] == [text for pair in examples for text in pair]


def git(*args):
    subprocess.run(["git", *args], check=True, capture_output=True)


def test_refuses_a_dirty_tree_for_main_runs(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    git("init", "-q")
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "edited.py").write_text("x = 1\n")
    with pytest.raises(SystemExit, match="uncommitted"):
        run_main(str(REPO / "configs" / "experiment.yaml"), "main", 1, None, None, allow_dirty=False)
    require_clean_tree("pilot-02", allow_dirty=False)
    require_clean_tree("debug-01", allow_dirty=False)
    require_clean_tree("main", allow_dirty=True)


def test_run_outputs_do_not_make_the_tree_dirty(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    git("init", "-q")
    for path in ("runs/main/run-1/calls.jsonl", "results/main/summary.json"):
        (tmp_path / path).parent.mkdir(parents=True)
        (tmp_path / path).write_text("{}\n")
    require_clean_tree("main", allow_dirty=False)


def test_cpp_answers_are_extracted_by_the_cpp_name():
    strlen = task("HumanEval_23_strlen", entry_point="strlen", cpp_name="string_length")
    assert [extraction_name(strlen, k) for k in ("C0", "B", "BO")] == ["string_length"] * 3
    assert extraction_name(strlen, "S1") == "strlen"


def test_b_prompt_carries_the_annotated_code():
    annotated = "def strlen(string: str) -> int:\n    return len(string)\n"
    strlen = task("HumanEval_23_strlen", entry_point="strlen", cpp_name="string_length")
    prompt = user_prompt(TEMPLATES, strlen, "B", annotated)
    assert annotated in prompt and "int string_length(int x)" in prompt


def test_few_shot_messages_pair_each_call_type_with_its_answer_language():
    (c0_q, c0_a), = few_shot_messages(TEMPLATES, "C0", [EXAMPLE])
    assert EXAMPLE.cpp_prompt.strip() in c0_q and c0_a == f"```cpp\n{EXAMPLE.cpp}\n```"
    (s1_q, s1_a), = few_shot_messages(TEMPLATES, "S1", [EXAMPLE])
    assert EXAMPLE.python_prompt in s1_q and s1_a == f"```python\n{EXAMPLE.python.strip()}\n```"
    for kind in ("B", "BO"):
        (q, a), = few_shot_messages(TEMPLATES, kind, [EXAMPLE])
        assert q == user_prompt(TEMPLATES, EXAMPLE, kind, EXAMPLE.python) and a == c0_a
