"""Load MultiPL-E C++ tasks with their typed Python prompts and reference Python (design doc §4.1).

Reads the files written by `study fetch`. This applies selection criteria (a) and (c) only;
criterion (b), that each reference solution passes its own tests, needs the sandbox.
"""

import ast
import json
import re
import warnings
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from pathlib import Path

CANONICAL_MARKER = "### Canonical solution below ###"
TESTS_MARKER = "### Unit tests below ###"
EXCLUDED_TYPES = ("std::any", "std::optional")

_NAME = re.compile(r"^(HumanEval|mbpp)_(\d+)_(.+)$")


@dataclass(frozen=True)
class Task:
    task_id: str  # MultiPL-E name, e.g. HumanEval_0_has_close_elements
    source: str  # "humaneval" | "mbpp"
    entry_point: str
    cpp_prompt: str
    cpp_signature: str
    cpp_tests: str
    python_prompt: str  # MultiPL-E typed Python prompt (signature + docstring)
    reference_python: str | None  # typed reference solution, before normalization
    python_tests: str  # check(candidate) + test_check()
    cpp_name: str  # the C++ function name; differs from entry_point only for HumanEval_23_strlen


def parse_task_name(name: str) -> tuple[str, int, str]:
    m = _NAME.match(name)
    if not m:
        raise ValueError(f"unrecognized task name: {name}")
    return m.group(1).lower(), int(m.group(2)), m.group(3)


def cpp_signature(prompt: str) -> str:
    """The function signature the C++ harness calls: the prompt's last line without its `{`."""
    return prompt.rstrip().splitlines()[-1].rstrip().removesuffix("{").rstrip()


def cpp_function_name(signature: str) -> str:
    """The function name in a C++ signature: the identifier just before the first `(`."""
    return signature.partition("(")[0].split()[-1]


def typed_tests(text: str) -> str:
    """Everything after the unit-tests marker in a MultiPL-E typed source file."""
    return text.partition(TESTS_MARKER)[2].strip()


def type_excluded(signature: str) -> bool:
    """Selection criterion (c): types with no unambiguous C++ mapping."""
    return any(t in signature for t in EXCLUDED_TYPES)


def split_typed_original(text: str) -> tuple[str, str]:
    """Split a MultiPL-E typed source file into (prompt, canonical solution body)."""
    head, _, rest = text.partition(CANONICAL_MARKER)
    solution, _, _ = rest.partition(TESTS_MARKER)
    return head.rstrip(), solution.strip("\n").rstrip()


def merge_annotations(typed_prompt: str, code: str, entry_point: str) -> str | None:
    """Put the typed signature's annotations onto reference code (MBPP has untyped solutions).

    Returns None if the code does not parse, lacks the entry point, or its arity differs.
    """
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)  # invalid escapes in benchmark code
            typed = ast.parse(typed_prompt)
            ref = ast.parse(code)
    except SyntaxError:
        return None
    typed_fn = next((n for n in typed.body if isinstance(n, ast.FunctionDef) and n.name == entry_point), None)
    ref_fn = next((n for n in ref.body if isinstance(n, ast.FunctionDef) and n.name == entry_point), None)
    if typed_fn is None or ref_fn is None:
        return None
    typed_args, ref_args = typed_fn.args.args, ref_fn.args.args
    if len(typed_args) != len(ref_args):
        return None
    for t, r in zip(typed_args, ref_args):
        r.annotation = t.annotation
    ref_fn.returns = typed_fn.returns
    imports = [n for n in typed.body if isinstance(n, (ast.Import, ast.ImportFrom))]
    ref.body = imports + ref.body
    return ast.unparse(ref)


def _read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_tasks(raw_dir: str | Path = "data/raw") -> list[Task]:
    raw = Path(raw_dir)
    mbpp_code = {r["task_id"]: r["code"] for r in _read_jsonl(raw / "mbpp" / "full.jsonl")}
    tasks = []
    for config, typed_dir in (("humaneval-cpp", "originals-with-cleaned-doctests"), ("mbpp-cpp", "mbpp-typed")):
        for row in _read_jsonl(raw / "multipl-e" / f"{config}.jsonl"):
            source, number, entry_point = parse_task_name(row["name"])
            typed_text = (raw / "multipl-e-src" / typed_dir / f"{row['name']}.py").read_text(encoding="utf-8")
            python_prompt, solution = split_typed_original(typed_text)
            if source == "humaneval":
                reference = f"{python_prompt}\n{solution}\n"
            else:
                reference = merge_annotations(python_prompt, mbpp_code.get(number, ""), entry_point)
            tasks.append(
                Task(
                    task_id=row["name"],
                    source=source,
                    entry_point=entry_point,
                    cpp_prompt=row["prompt"],
                    cpp_signature=cpp_signature(row["prompt"]),
                    cpp_tests=row["tests"],
                    python_prompt=python_prompt,
                    reference_python=reference,
                    python_tests=typed_tests(typed_text),
                    cpp_name=cpp_function_name(cpp_signature(row["prompt"])),
                )
            )
    return tasks


def save_tasks(tasks: Iterable[Task], path: Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(asdict(t), ensure_ascii=False) + "\n" for t in tasks), encoding="utf-8")


def load_selected_tasks(path: str | Path = "data/tasks/tasks.jsonl") -> list[Task]:
    return [Task(**row) for row in _read_jsonl(Path(path))]


def select_tasks(tasks_file: str | Path, sample: str | None, limit: int | None) -> list[Task]:
    """The curated tasks, optionally only those in a pilot's sample.json, then the first `limit`."""
    tasks = load_selected_tasks(tasks_file)
    if sample:
        wanted = set(json.loads(Path(sample).read_text(encoding="utf-8"))["task_ids"])
        missing = sorted(wanted - {t.task_id for t in tasks})
        if missing:
            print(f"warning: {len(missing)} tasks of {sample} are not in {tasks_file}: {', '.join(missing)}")
        tasks = [t for t in tasks if t.task_id in wanted]
    return tasks[:limit] if limit else tasks


@dataclass(frozen=True)
class FewShotExample:
    task_id: str
    cpp_prompt: str
    python_prompt: str
    cpp_signature: str
    python: str  # prepared reference (normalize, RightTyper, normalize)
    cpp: str  # hand-written solution, verified against the task's C++ tests


def save_few_shot(examples: Iterable[FewShotExample], path: Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(asdict(e), ensure_ascii=False) + "\n" for e in examples), encoding="utf-8")


def load_few_shot(path: str | Path) -> list[FewShotExample]:
    return [FewShotExample(**row) for row in _read_jsonl(Path(path))]
