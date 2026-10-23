import shutil
import subprocess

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
