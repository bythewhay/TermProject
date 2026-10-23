import os
import select
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from transpile_study.shared.inference import server as server_module
from transpile_study.shared.inference.server import LlamaServer
from transpile_study.shared.sandbox import runner as runner_module
from transpile_study.shared.sandbox.runner import Sandbox, SandboxError
from transpile_study.shared.spawn import own_session

linux_only = pytest.mark.skipif(not sys.platform.startswith("linux"), reason="needs Linux (/proc, prctl)")


def alive(pid: int) -> bool:
    """Running and not a zombie."""
    try:
        stat = Path(f"/proc/{pid}/stat").read_text()
    except FileNotFoundError:
        return False
    return stat.rpartition(")")[2].split()[0] != "Z"


def start_parent(script: str) -> tuple[subprocess.Popen, list[str]]:
    """Run `script` as the leader of its own process group, so signals to that group spare pytest.
    Returns the process and the words of the first line it prints."""
    proc = subprocess.Popen([sys.executable, "-c", script], stdout=subprocess.PIPE, text=True, start_new_session=True)
    ready, _, _ = select.select([proc.stdout], [], [], 10)
    if not ready:
        os.killpg(proc.pid, signal.SIGKILL)
        pytest.fail("parent process did not start")
    return proc, proc.stdout.readline().split()


def kill_quietly(*pids: int) -> None:
    for pid in pids:
        try:
            os.kill(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass


@linux_only
def test_a_child_in_its_own_session_survives_sigint_to_the_parents_group():
    # Like `study run`: the parent handles SIGINT (its StopFlag), and the terminal signals the whole group.
    proc, words = start_parent(
        "import signal, subprocess, threading\n"
        "from transpile_study.shared.spawn import own_session\n"
        "got = threading.Event()\n"
        "signal.signal(signal.SIGINT, lambda *a: got.set())\n"
        "plain = subprocess.Popen(['sleep', '30'])\n"
        "isolated = subprocess.Popen(['sleep', '30'], **own_session())\n"
        "print(plain.pid, isolated.pid, flush=True)\n"
        "got.wait(10)\n"
        "try:\n    plain.wait(timeout=5)\nexcept subprocess.TimeoutExpired:\n    pass\n"
        "print(plain.poll(), isolated.poll(), flush=True)\n"
        "plain.kill(); isolated.kill(); plain.wait(); isolated.wait()\n"
    )
    plain_pid, isolated_pid = map(int, words)
    try:
        os.killpg(proc.pid, signal.SIGINT)
        out, _ = proc.communicate(timeout=20)
    finally:
        kill_quietly(proc.pid, plain_pid, isolated_pid)
    assert out.split() == [str(-signal.SIGINT), "None"]   # the plain child died; the isolated one ran on


@linux_only
def test_a_die_with_parent_child_is_terminated_when_its_parent_is_killed():
    proc, words = start_parent(
        "import subprocess, time\n"
        "from transpile_study.shared.spawn import own_session\n"
        "bound = subprocess.Popen(['sleep', '30'], **own_session(die_with_parent=True))\n"
        "orphan = subprocess.Popen(['sleep', '30'], **own_session())\n"
        "print(bound.pid, orphan.pid, flush=True)\n"
        "time.sleep(30)\n"
    )
    bound_pid, orphan_pid = map(int, words)
    try:
        proc.kill()   # SIGKILL: no cleanup code in the parent runs
        proc.wait(timeout=10)
        deadline = time.monotonic() + 5
        while alive(bound_pid) and time.monotonic() < deadline:
            time.sleep(0.05)
        assert not alive(bound_pid)
        assert alive(orphan_pid)   # without die_with_parent the child is orphaned
    finally:
        kill_quietly(bound_pid, orphan_pid)


class _ExitedProcess:
    returncode = 1

    def poll(self):
        return 1


@linux_only
def test_llama_server_is_spawned_in_its_own_session_and_dies_with_its_parent(monkeypatch, tmp_path):
    seen = {}

    def fake_popen(args, **kwargs):
        seen.update(kwargs)
        return _ExitedProcess()

    monkeypatch.setattr(server_module.subprocess, "Popen", fake_popen)
    server = LlamaServer("llama", "model.gguf", {"host": "127.0.0.1", "port": 1, "ctx_size": 1, "n_gpu_layers": 0,
                                                 "flash_attn": "off", "cache_type": "f16"}, tmp_path / "server.log")
    with pytest.raises(RuntimeError, match="exited"):
        server.__enter__()
    assert seen["start_new_session"] is True and callable(seen["preexec_fn"])


SANDBOX_CFG = {"engine": "docker", "image": "img", "network": "none", "memory": "1g", "cpus": 1, "pids_limit": 8,
               "output_limit_bytes": 100, "max_file_bytes": 100}


def test_sandbox_docker_clients_are_spawned_in_their_own_session(monkeypatch):
    calls = []

    def fake_run(argv, **kwargs):
        calls.append((argv[1], kwargs))
        return subprocess.CompletedProcess(argv, 0, stdout="sha256:abc\n", stderr="")

    monkeypatch.setattr(runner_module.subprocess, "run", fake_run)
    sandbox = Sandbox(SANDBOX_CFG, label="main")
    with pytest.raises(SandboxError, match="without a result"):   # the fake never writes result.json
        sandbox.run({}, [])
    sandbox.describe()
    assert [cmd for cmd, _ in calls] == ["run", "image", "run", "run", "run", "run"]
    assert all(kwargs.get("start_new_session") is True for _, kwargs in calls)


def test_own_session_without_die_with_parent_only_starts_a_new_session():
    assert own_session() == {"start_new_session": True}
