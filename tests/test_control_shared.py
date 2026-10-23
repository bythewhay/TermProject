import os
import signal
import subprocess
import sys

import pytest

from transpile_study.shared.control import LockHeld, StopFlag, gpu_lock, hold_lock, run_lock
from transpile_study.shared.parallel import run_parallel


def test_stop_flag_set_and_is_set():
    flag = StopFlag()
    assert not flag.is_set()
    flag.set()
    assert flag.is_set()


def test_sigterm_sets_the_flag_and_handlers_are_restored():
    old_term, old_int = signal.getsignal(signal.SIGTERM), signal.getsignal(signal.SIGINT)
    flag = StopFlag()
    try:
        flag.install()
        os.kill(os.getpid(), signal.SIGTERM)
        assert flag.is_set()
    finally:
        signal.signal(signal.SIGTERM, old_term)
        signal.signal(signal.SIGINT, old_int)


def test_second_sigint_raises_keyboard_interrupt():
    old_term, old_int = signal.getsignal(signal.SIGTERM), signal.getsignal(signal.SIGINT)
    flag = StopFlag()
    try:
        flag.install()
        os.kill(os.getpid(), signal.SIGINT)
        assert flag.is_set()
        with pytest.raises(KeyboardInterrupt):
            os.kill(os.getpid(), signal.SIGINT)
    finally:
        signal.signal(signal.SIGTERM, old_term)
        signal.signal(signal.SIGINT, old_int)


def test_second_holder_of_a_lock_is_refused(tmp_path):
    with hold_lock(tmp_path / ".lock"):
        r = subprocess.run([sys.executable, "-c",
            f"from transpile_study.shared.control import hold_lock; from pathlib import Path\n"
            f"with hold_lock(Path({str(tmp_path / '.lock')!r})): pass"], capture_output=True, text=True)
        assert r.returncode != 0 and "LockHeld" in r.stderr
        assert str(os.getpid()) in r.stderr


def test_lock_can_be_retaken_after_release(tmp_path):
    with hold_lock(tmp_path / ".lock"):
        pass
    with hold_lock(tmp_path / ".lock"):
        pass


def test_same_process_cannot_take_a_lock_twice(tmp_path):
    with hold_lock(tmp_path / ".lock"):
        with pytest.raises(LockHeld):
            with hold_lock(tmp_path / ".lock"):
                pass


def test_run_lock_creates_the_run_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with run_lock("main"):
        assert (tmp_path / "runs" / "main" / ".lock").exists()


def test_gpu_lock_uses_runs_gpu_lock(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with gpu_lock():
        assert (tmp_path / "runs" / ".gpu.lock").exists()


def test_run_parallel_with_one_worker_keeps_order():
    seen = []
    run_parallel([3, 1, 2], lambda i: i, 1, lambda item, r: seen.append(item))
    assert seen == [3, 1, 2]


def test_run_parallel_stops_starting_new_items():
    stop, seen = StopFlag(), []
    def on_result(item, result): seen.append(item); stop.set()
    assert run_parallel(range(10), lambda i: i, 1, on_result, stop) == 9 and seen == [0]


def test_run_parallel_survives_a_failing_item(capsys):
    seen = []
    run_parallel([1, 0, 2], lambda i: 1 / i, 2, lambda item, r: seen.append(item))
    assert sorted(seen) == [1, 2]
    assert "ZeroDivisionError" in capsys.readouterr().err


def test_run_parallel_runs_on_result_in_the_calling_thread():
    import threading
    threads = []
    run_parallel(range(5), lambda i: i, 3, lambda item, r: threads.append(threading.current_thread()))
    assert set(threads) == {threading.current_thread()}


@pytest.mark.parametrize("workers", [0, -3])
def test_run_parallel_treats_non_positive_workers_as_one(workers):
    seen = []
    run_parallel([1, 2, 3], lambda i: i, workers, lambda item, r: seen.append(item))
    assert seen == [1, 2, 3]
