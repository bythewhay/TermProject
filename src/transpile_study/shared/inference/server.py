"""Start and stop a pinned llama.cpp server (design doc §4.5: one slot, prompt cache off)."""

import subprocess
import time
from pathlib import Path
from typing import Self

import httpx

from transpile_study.shared.spawn import own_session

GPU_FIELDS = ["name", "driver_version", "memory.used", "memory.total", "temperature.gpu", "clocks.sm", "power.draw"]


def gpu_snapshot() -> dict:
    """One nvidia-smi reading for GPU 0 (memory in MiB, clock in MHz, power in W)."""
    out = subprocess.run(
        ["nvidia-smi", f"--query-gpu={','.join(GPU_FIELDS)}", "--format=csv,noheader,nounits", "-i", "0"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    values = [v.strip() for v in out.split(",")]
    snap = dict(zip(GPU_FIELDS, values))
    for key in GPU_FIELDS[2:]:
        try:
            snap[key] = float(snap[key])
        except ValueError:
            pass
    return snap


def llama_version(llama_bin: str) -> str:
    out = subprocess.run([llama_bin, "version"], capture_output=True, text=True, check=False)
    return (out.stdout + out.stderr).strip()


class LlamaServer:
    def __init__(self, llama_bin: str, model_path: str, cfg: dict, log_path: Path):
        self.llama_bin = llama_bin
        self.model_path = model_path
        self.cfg = cfg
        self.log_path = log_path
        self.proc: subprocess.Popen | None = None

    @property
    def base_url(self) -> str:
        return f"http://{self.cfg['host']}:{self.cfg['port']}"

    def args(self) -> list[str]:
        c = self.cfg
        return [
            self.llama_bin, "serve",
            "--model", self.model_path,
            "--host", c["host"], "--port", str(c["port"]),
            "--ctx-size", str(c["ctx_size"]),
            "--n-gpu-layers", str(c["n_gpu_layers"]),
            "--flash-attn", c["flash_attn"],
            "--cache-type-k", c["cache_type"], "--cache-type-v", c["cache_type"],
            "--parallel", "1",
            "--no-cache-prompt",
            # Fail instead of silently shrinking the context or offloading layers to the CPU.
            "--fit", "off",
        ]

    def __enter__(self) -> Self:
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        log = self.log_path.open("a", encoding="utf-8")
        # Its own session, so a terminal Ctrl-C (the caller's stop request) cannot kill the call in flight;
        # dies with its parent, so a killed caller leaves no server holding the GPU.
        self.proc = subprocess.Popen(self.args(), stdout=log, stderr=subprocess.STDOUT,
                                     **own_session(die_with_parent=True))
        deadline = time.monotonic() + self.cfg.get("startup_timeout_s", 300)
        while time.monotonic() < deadline:
            if self.proc.poll() is not None:
                raise RuntimeError(f"llama server exited with code {self.proc.returncode}; see {self.log_path}")
            try:
                if httpx.get(f"{self.base_url}/health", timeout=2).status_code == 200:
                    return self
            except httpx.HTTPError:
                pass
            time.sleep(1)
        self.__exit__(None, None, None)
        raise TimeoutError(f"llama server did not become healthy; see {self.log_path}")

    def __exit__(self, *exc) -> None:
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait()
