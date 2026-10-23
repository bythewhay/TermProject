"""Run the pilot: `llama bench`, then every LLM call type in every configuration on a task sample.

Call types (design doc §4.2):
  C0  direct C++ generation from the MultiPL-E C++ prompt
  S1  stage-1 Python from the typed Python prompt
  B   LLM translation of the (normalized) stage-1 Python; queued once its S1 call has extractable code
  BO  LLM translation of the (normalized) reference Python

Pilot-only shortcuts: no RightTyper annotation (translation input is normalized but unannotated),
provisional few-shot examples, no compilation or testing. Every call is appended to calls.jsonl as
it finishes, so an interrupted run resumes where it stopped.
"""

import hashlib
import json
import random
import subprocess
import time
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path

import yaml

from transpile_study.shared.normalize import normalize_python
from transpile_study.shared.tasks import Task, load_tasks, type_excluded
from transpile_study.shared.extract import extract_answer
from transpile_study.shared.inference.client import LlamaClient
from transpile_study.shared.inference.server import LlamaServer, gpu_snapshot, llama_version
from transpile_study.shared.prompts import build_messages, load_template, render

INDEPENDENT_KINDS = ("C0", "S1", "BO")
LANGUAGE = {"C0": "cpp", "S1": "python", "B": "cpp", "BO": "cpp"}

Call = tuple[str, str, str]  # (task_id, kind, configuration)


def call_seed(task_id: str, kind: str, config: str, run: int) -> int:
    """Fixed sampling seed per (task, call type, configuration, run) (§4.5)."""
    digest = hashlib.sha256(f"{task_id}|{kind}|{config}|{run}".encode()).digest()
    return int.from_bytes(digest[:4], "big") % 2**31


def stratified_sample(tasks: list, n: int, seed: int) -> list:
    """Fixed random sample with each dataset represented in proportion (largest remainder)."""
    strata: dict[str, list] = {}
    for t in sorted(tasks, key=lambda t: t.task_id):
        strata.setdefault(t.source, []).append(t)
    total = len(tasks)
    quotas = {s: n * len(ts) / total for s, ts in strata.items()}
    counts = {s: int(q) for s, q in quotas.items()}
    for s in sorted(quotas, key=lambda s: quotas[s] - counts[s], reverse=True)[: n - sum(counts.values())]:
        counts[s] += 1
    rng = random.Random(seed)
    sample = [t for s in sorted(strata) for t in rng.sample(strata[s], counts[s])]
    return sorted(sample, key=lambda t: t.task_id)


def run_queue(queue: list[Call], execute: Callable[[Call], dict], rng: random.Random) -> None:
    """Execute calls in random order; a B call joins the queue, at a random later position, once
    its stage-1 call yields extractable Python. Interleaving keeps GPU drift from lining up with
    any one condition (§4.5)."""
    queue = list(queue)
    rng.shuffle(queue)
    i = 0
    while i < len(queue):
        task_id, kind, config = queue[i]
        record = execute(queue[i])
        if kind == "S1" and record["extraction"] == "ok":
            queue.insert(rng.randint(i + 1, len(queue)), (task_id, "B", config))
        i += 1


class Pilot:
    def __init__(self, config_path: str, run_id: str):
        self.root = Path.cwd()
        self.cfg = yaml.safe_load(Path(config_path).read_text(encoding="utf-8"))
        self.model_cfg = yaml.safe_load((Path("configs/models") / f"{self.cfg['model']}.yaml").read_text(encoding="utf-8"))
        self.model_path = str(Path(self.model_cfg["path"]).expanduser())
        self.llama_bin = str(Path(self.cfg["llama_bin"]).expanduser())
        self.run_dir = Path("runs") / run_id
        self.run_dir.mkdir(parents=True, exist_ok=True)
        self.calls_path = self.run_dir / "calls.jsonl"

        p = self.cfg["prompts"]
        self.system = load_template(p["system"])
        self.templates = {k: load_template(p[k]) for k in ("direct_cpp", "stage1_python", "translate_py_cpp")}
        self.few_shot_spec = yaml.safe_load(Path(p["few_shot"]).read_text(encoding="utf-8"))["tasks"]

    # ---- tasks -------------------------------------------------------------------------------

    def select_tasks(self, limit: int | None) -> tuple[list[Task], dict[str, Task]]:
        tasks = {t.task_id: t for t in load_tasks("data/raw")}
        few_shot = {e["task_id"] for e in self.few_shot_spec}
        eligible = [t for t in tasks.values() if not type_excluded(t.cpp_signature) and t.task_id not in few_shot]
        # A task without a usable reference (an MBPP solution whose function name or parameter count
        # differs from MultiPL-E's signature) is excluded from the study, not only from the oracles.
        kept = [t for t in eligible if t.reference_python is not None]
        s = self.cfg["sample"]
        sample = stratified_sample(kept, s["n_tasks"], s["seed"])
        info = {
            "seed": s["seed"],
            "task_ids": [t.task_id for t in sample],
            "kept_sizes": {src: sum(t.source == src for t in kept) for src in ("humaneval", "mbpp")},
            "pool_size": len(kept),
            "few_shot": sorted(few_shot),
            "type_excluded": sorted(t.task_id for t in tasks.values() if type_excluded(t.cpp_signature)),
            "no_reference": sorted(t.task_id for t in eligible if t.reference_python is None),
        }
        path = self.run_dir / "sample.json"
        if path.exists() and json.loads(path.read_text())["task_ids"] != info["task_ids"]:
            raise SystemExit(f"{path} holds a different sample; use a new --run-id")
        path.write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
        if limit:
            sample = stratified_sample(sample, limit, s["seed"])
        return sample, tasks

    # ---- prompts -----------------------------------------------------------------------------

    def _user_prompt(self, task: Task, kind: str, python_code: str | None = None) -> str:
        if kind == "C0":
            return render(self.templates["direct_cpp"], cpp_prompt=task.cpp_prompt.strip())
        if kind == "S1":
            return render(self.templates["stage1_python"], python_prompt=task.python_prompt)
        return render(self.templates["translate_py_cpp"], cpp_signature=task.cpp_signature, python_code=python_code)

    def few_shot_examples(self, kind: str, tasks: dict[str, Task]) -> list[tuple[str, str]]:
        examples = []
        for spec in self.few_shot_spec:
            task = tasks[spec["task_id"]]
            reference, _ = normalize_python(task.reference_python)
            cpp_answer = f"```cpp\n{spec['cpp'].strip()}\n```"
            if kind == "S1":
                examples.append((self._user_prompt(task, kind), f"```python\n{reference}\n```"))
            else:
                examples.append((self._user_prompt(task, kind, reference), cpp_answer))
        return examples

    # ---- run ---------------------------------------------------------------------------------

    def write_manifest(self) -> None:
        path = self.run_dir / "manifest.json"
        manifest = json.loads(path.read_text()) if path.exists() else {}
        if "model_sha256" not in manifest:
            print(f"hashing {self.model_path} ...")
            h = hashlib.sha256()
            with open(self.model_path, "rb") as f:
                for chunk in iter(lambda: f.read(1 << 24), b""):
                    h.update(chunk)
            manifest["model_sha256"] = h.hexdigest()
        commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=False).stdout.strip()
        status = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True, check=False)
        dirty = bool(status.stdout.strip())
        manifest.update({
            "started_at": manifest.get("started_at") or datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "config": self.cfg,
            "model": {**self.model_cfg, "resolved_path": self.model_path},
            "llama_version": llama_version(self.llama_bin),
            "git_commit": commit + ("-dirty" if dirty else ""),
            "gpu_idle": gpu_snapshot(),
        })
        path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    def done_calls(self) -> dict[Call, dict]:
        if not self.calls_path.exists():
            return {}
        records = [json.loads(line) for line in self.calls_path.read_text(encoding="utf-8").splitlines() if line]
        return {(r["task_id"], r["kind"], r["config"]): r for r in records}

    def run_calls(self, sample: list[Task], tasks: dict[str, Task]) -> None:
        run = 1
        configs = self.cfg["configurations"]
        done = self.done_calls()
        planned = [(t.task_id, k, c) for c in configs for t in sample for k in INDEPENDENT_KINDS]
        pending = [call for call in planned if call not in done]
        # B calls whose stage 1 already finished in an earlier, interrupted session.
        pending += [
            (tid, "B", c) for (tid, k, c), r in done.items()
            if k == "S1" and r["extraction"] == "ok" and (tid, "B", c) not in done
        ]
        if not pending:
            print("all calls already done")
            return
        examples = {(k, c): self.few_shot_examples(k, tasks) if configs[c]["few_shot"] else []
                    for k in LANGUAGE for c in configs}

        server = LlamaServer(self.llama_bin, self.model_path, self.cfg["server"], self.run_dir / "server.log")
        with server, self.calls_path.open("a", encoding="utf-8") as out:
            manifest_path = self.run_dir / "manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest.setdefault("gpu_server_loaded", []).append(gpu_snapshot())
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

            client = LlamaClient(server.base_url)
            started = time.monotonic()
            n_session = 0

            def execute(call: Call) -> dict:
                nonlocal n_session
                task_id, kind, config = call
                task = tasks[task_id]
                input_removed = None
                python_code = None
                if kind == "B":
                    s1 = done[(task_id, "S1", config)]
                    python_code, input_removed = normalize_python(s1["code"])
                elif kind == "BO":
                    python_code, input_removed = normalize_python(task.reference_python)
                messages = build_messages(self.system, self._user_prompt(task, kind, python_code), examples[(kind, config)])
                thinking = configs[config]["thinking"]
                seed = call_seed(task_id, kind, config, run)
                result = client.chat(
                    messages,
                    thinking=thinking,
                    sampling=self.cfg["sampling"]["thinking" if thinking else "non_thinking"],
                    max_tokens=self.cfg["max_tokens"],
                    seed=seed,
                )
                extraction = extract_answer(result.raw, LANGUAGE[kind], task.entry_point)
                record = {
                    "run": run, "task_id": task_id, "source": task.source, "kind": kind, "config": config,
                    "thinking": thinking, "few_shot": configs[config]["few_shot"], "seed": seed,
                    "max_tokens": self.cfg["max_tokens"], "messages": messages,
                    **result.to_dict(),
                    "truncated": result.finish_reason == "length",
                    "extraction": extraction.status, "code": extraction.code,
                    "input_removed": input_removed,
                    "gpu": gpu_snapshot(),
                    "finished_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                }
                out.write(json.dumps(record, ensure_ascii=False) + "\n")
                out.flush()
                done[call] = record

                # Every S1 call adds one B call unless its Python cannot be extracted.
                s1_failed = sum(1 for (_, k, _), r in done.items() if k == "S1" and r["extraction"] != "ok")
                n_expected = len(planned) + len(planned) // len(INDEPENDENT_KINDS) - s1_failed
                n_session += 1
                eta = (time.monotonic() - started) / n_session * (n_expected - len(done))
                rate = result.completion_tokens / (result.predicted_ms / 1000) if result.predicted_ms else 0
                print(
                    f"[{len(done):4d}/{n_expected}] {config:<8} {kind:<2} {task_id[:34]:<34} "
                    f"in={result.prompt_tokens:5d} rsn={result.reasoning_tokens:5d} out={result.output_tokens:5d} "
                    f"{result.wall_s:6.1f}s {rate:5.1f} tok/s {result.finish_reason:<6} {extraction.status:<16} "
                    f"eta {eta / 60:5.0f} min",
                    flush=True,
                )
                return record

            run_queue(pending, execute, random.Random(self.cfg["sample"]["seed"] + len(done)))
            client.close()


def run_pilot(config_path: str, run_id: str, limit: int | None, skip_bench: bool, report_only: bool) -> None:
    from transpile_study.pilot.components.bench import run_bench
    from transpile_study.pilot.components.report import write_report

    pilot = Pilot(config_path, run_id)
    if not report_only:
        sample, tasks = pilot.select_tasks(limit)
        pilot.write_manifest()
        print(f"run dir: {pilot.run_dir}  tasks: {len(sample)}")
        if not skip_bench and not (pilot.run_dir / "bench.json").exists():
            run_bench(pilot.llama_bin, pilot.model_path, pilot.cfg["bench"], pilot.run_dir / "bench.json")
        pilot.run_calls(sample, tasks)
    write_report(pilot.run_dir, pilot.cfg)
