"""Loads the main-run configuration."""

from pathlib import Path

import yaml


def load_config(path: str = "configs/experiment.yaml") -> dict:
    return yaml.safe_load(Path(path).read_text())
