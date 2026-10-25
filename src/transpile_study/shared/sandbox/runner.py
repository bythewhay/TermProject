"""Host side of the sandbox: one `docker run` per call, driven by driver.py inside."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from transpile_study.shared.spawn import own_session

DRIVER = Path(__file__).with_name("driver.py")
RETRY_ATTEMPTS = 3       # tries of one sandbox call when the container fails (SandboxError)
RETRY_BACKOFF_S = 5.0    # waits 5 s, then 10 s
KILL_TIMEOUT_S = 30.0    # `<engine> kill` of a container that outlived its outer timeout


@dataclass(frozen=True)
class Step:
    name: str
    argv: list[str]
    timeout_s: float
    env: dict[str, str] = field(default_factory=dict)
    stop_on_failure: bool = True


@dataclass(frozen=True)
class StepResult:
    name: str
    exit_code: int | None   # None when timed out; negative = killed by that signal
    timed_out: bool
    seconds: float          # measured inside the container around the process
    stdout: str             # last output_limit_bytes, decoded with errors="replace"
    stderr: str


@dataclass(frozen=True)
class SandboxResult:
    steps: list[StepResult]   # steps that ran, in order
    files: dict[str, str]     # collected files that exist after the run


class SandboxError(RuntimeError):
    """The container failed to start, or outlived its outer timeout."""


def retry_sandbox[T](fn: Callable[[], T], what: str) -> T:
    """fn(), tried up to RETRY_ATTEMPTS times in all while it raises SandboxError, so one transient Docker
    failure does not halt a long run. Any other exception is deterministic and propagates at once."""
    for attempt in range(1, RETRY_ATTEMPTS):
        try:
            return fn()
        except SandboxError as e:
            wait = RETRY_BACKOFF_S * attempt
            print(f"{what}: {e}; retrying in {wait:g} s (attempt {attempt + 1} of {RETRY_ATTEMPTS})",
                  file=sys.stderr, flush=True)
            time.sleep(wait)
    return fn()


class Sandbox:
    def __init__(self, cfg: dict, grace_s: float = 30.0, label: str | None = None):
        self.cfg = cfg
        self.grace_s = grace_s
        self.label = label

    def argv(self, workdir: Path, name: str) -> list[str]:
        c = self.cfg
        argv = [
            c["engine"], "run", "--rm", "--name", name,
            "--network", c["network"],
            "--memory", c["memory"], "--memory-swap", c["memory"],
            "--cpus", str(c["cpus"]), "--pids-limit", str(c["pids_limit"]),
            "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
            "--user", f"{os.getuid()}:{os.getgid()}", "-e", "HOME=/tmp", "-w", "/work",
            "-v", f"{workdir}:/work", "-v", f"{DRIVER}:/driver/driver.py:ro",
        ]
        if self.label:
            argv += ["--label", f"transpile-study.run={self.label}"]
        return argv + [c["image"], "python3", "/driver/driver.py", "/work/spec.json"]

    def run(self, files: dict[str, str], steps: list[Step], collect: Sequence[str] = ()) -> SandboxResult:
        workdir = Path(tempfile.mkdtemp(prefix="ts-"))
        try:
            for rel, text in files.items():
                path = workdir / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
            spec = {
                "steps": [{"name": s.name, "argv": s.argv, "timeout_s": s.timeout_s, "env": s.env,
                           "stop_on_failure": s.stop_on_failure} for s in steps],
                "output_limit_bytes": self.cfg["output_limit_bytes"],
                "max_file_bytes": self.cfg["max_file_bytes"],
            }
            (workdir / "spec.json").write_text(json.dumps(spec))

            name = f"ts-{uuid.uuid4().hex[:12]}"
            outer = sum(s.timeout_s for s in steps) + self.grace_s
            try:
                # Own session: a terminal Ctrl-C must not reach the container through `docker run`.
                proc = subprocess.run(self.argv(workdir, name), capture_output=True, text=True,
                                      timeout=outer, errors="replace", **own_session())
            except subprocess.TimeoutExpired:
                _kill(self.cfg["engine"], name)
                raise SandboxError(f"container {name} outlived its {outer:.0f}s outer timeout") from None
            except OSError as e:
                raise SandboxError(f"could not start {self.cfg['engine']}: {e}") from e

            result_path = workdir / "result.json"
            if not result_path.exists():
                raise SandboxError(f"container {name} exited {proc.returncode} without a result: "
                                   f"{proc.stderr.strip()[-500:]}")
            data = json.loads(result_path.read_text())
            return SandboxResult([StepResult(**s) for s in data["steps"]], _collect(workdir, collect))
        finally:
            shutil.rmtree(workdir, ignore_errors=True)

    def image_id(self) -> str:
        """The configured image's id (`<engine> image inspect`); SandboxError when it cannot be read."""
        return _run_checked(self.cfg["engine"], "image", "inspect", "-f", "{{.Id}}", self.cfg["image"])

    def describe(self) -> dict:
        engine, image = self.cfg["engine"], self.cfg["image"]

        def in_image(*cmd: str) -> str:
            label = ["--label", f"transpile-study.run={self.label}"] if self.label else []
            name = f"ts-{uuid.uuid4().hex[:12]}"
            return _run_checked(engine, "run", "--rm", "--name", name, "--network", "none", *label,
                                image, *cmd).splitlines()[0]

        return {
            "image_id": self.image_id(),
            "versions": {
                "g++": in_image("g++", "--version"),
                "python3": in_image("python3", "--version"),
                "py2many": in_image("py2many", "--version"),
                "righttyper": in_image("python3", "-m", "righttyper", "--version"),
            },
        }


def _kill(engine: str, name: str) -> None:
    """`<engine> kill <name>`, bounded by KILL_TIMEOUT_S so a hung engine cannot hang the run."""
    try:
        subprocess.run([engine, "kill", name], capture_output=True, timeout=KILL_TIMEOUT_S, **own_session())
    except (OSError, subprocess.TimeoutExpired) as e:
        print(f"warning: {engine} kill {name} failed ({e}); the container may still be running",
              file=sys.stderr, flush=True)


def _run_checked(*cmd: str, timeout: float = 120) -> str:
    """The stripped stdout of `cmd`; SandboxError if it cannot run, fails, or prints nothing."""
    try:
        r = subprocess.run(list(cmd), capture_output=True, text=True, errors="replace", timeout=timeout,
                           **own_session())
    except (OSError, subprocess.TimeoutExpired) as e:
        raise SandboxError(f"{' '.join(cmd)}: {e}") from e
    text = r.stdout.strip()
    if r.returncode != 0 or not text:
        raise SandboxError(f"{' '.join(cmd)} exited {r.returncode}: {(r.stderr.strip() or text)[-300:]}")
    return text


def _collect(workdir: Path, collect: Sequence[str]) -> dict[str, str]:
    """Read collected files, ignoring anything that resolves outside the work dir (symlinks)."""
    root = workdir.resolve()
    collected = {}
    for rel in collect:
        path = (workdir / rel).resolve()
        if path.is_relative_to(root) and path.is_file():
            collected[rel] = path.read_text(errors="replace")
    return collected
