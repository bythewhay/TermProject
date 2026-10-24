import shutil
import subprocess
from pathlib import Path

import pytest

from transpile_study.shared.config import load_config
from transpile_study.shared.sandbox.runner import Sandbox


@pytest.fixture(scope="session")
def cfg() -> dict:
    return load_config()


@pytest.fixture(scope="session")
def sandbox(cfg) -> Sandbox:
    sb = cfg["sandbox"]
    engine = sb["engine"]
    if shutil.which(engine) is None:
        pytest.skip(f"{engine} not on PATH")
    probe = subprocess.run([engine, "image", "inspect", sb["image"]], capture_output=True, text=True)
    if probe.returncode != 0:
        reason = probe.stderr.strip().splitlines()[-1] if probe.stderr.strip() else "unknown error"
        pytest.skip(f"sandbox image {sb['image']} unavailable ({reason})")
    return Sandbox(sb)


@pytest.fixture
def commit(tmp_path, monkeypatch):
    """A fresh git repository as the working directory. commit({path: text}) writes and commits those
    files and returns the new HEAD."""
    monkeypatch.chdir(tmp_path)

    def git(*args: str) -> str:
        return subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@example.com",
                               "-c", "commit.gpgsign=false", *args], check=True, capture_output=True, text=True).stdout

    def commit_files(files: dict[str, str]) -> str:
        for path, text in files.items():
            Path(path).parent.mkdir(parents=True, exist_ok=True)
            Path(path).write_text(text)
        git("add", *files)
        git("commit", "-q", "-m", "edit")
        return git("rev-parse", "HEAD").strip()

    git("init", "-q")
    return commit_files
