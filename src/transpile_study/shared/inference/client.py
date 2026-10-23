"""Client for llama.cpp's OpenAI-compatible chat endpoint, with per-call token and timing records.

Token accounting (design doc §4.6):
  input      the prompt token count reported by the server
  reasoning  the <think>...</think> span, tokenized with the model's own tokenizer (server /tokenize)
  output     the remaining completion tokens (the visible answer)
"""

import time
from collections.abc import Callable
from dataclasses import asdict, dataclass

import httpx

from transpile_study.shared.extract import split_reasoning


def split_token_counts(raw: str, completion_tokens: int, thinking: bool, count_tokens: Callable[[str], int]) -> tuple[int, int]:
    """Return (reasoning, output) tokens for one completion.

    With thinking off, Qwen3's template puts an empty <think></think> block in the prompt, and
    llama.cpp echoes it into the response; the model never generated it, so it costs nothing.
    """
    if not thinking:
        return 0, completion_tokens
    span, _ = split_reasoning(raw)
    reasoning = min(count_tokens(span), completion_tokens) if span else 0
    return reasoning, completion_tokens - reasoning


@dataclass
class ChatResult:
    raw: str  # full response text, <think> span included
    finish_reason: str  # "stop" | "length"
    prompt_tokens: int
    completion_tokens: int
    reasoning_tokens: int
    output_tokens: int
    cached_tokens: int  # must stay 0: prompt caching is off so prefill covers the full input
    prompt_ms: float
    predicted_ms: float
    wall_s: float

    def to_dict(self) -> dict:
        return asdict(self)


class LlamaClient:
    def __init__(self, base_url: str, timeout_s: float = 3600.0):
        self.http = httpx.Client(base_url=base_url, timeout=timeout_s)

    def count_tokens(self, text: str) -> int:
        resp = self.http.post("/tokenize", json={"content": text, "parse_special": True})
        resp.raise_for_status()
        return len(resp.json()["tokens"])

    def chat(self, messages: list[dict], *, thinking: bool, sampling: dict, max_tokens: int, seed: int) -> ChatResult:
        body = {
            "messages": messages,
            "max_tokens": max_tokens,
            "seed": seed,
            **sampling,
            # Qwen3's chat-template switch, so the switch never appears in the prompt text (§4.3).
            "chat_template_kwargs": {"enable_thinking": thinking},
            # Keep the raw text; the <think> span is split off here, not by the server.
            "reasoning_format": "none",
            "cache_prompt": False,
        }
        start = time.perf_counter()
        resp = self.http.post("/v1/chat/completions", json=body)
        wall_s = time.perf_counter() - start
        resp.raise_for_status()
        data = resp.json()
        choice, usage, timings = data["choices"][0], data["usage"], data["timings"]
        raw = choice["message"].get("content") or ""
        reasoning, output = split_token_counts(raw, usage["completion_tokens"], thinking, self.count_tokens)
        return ChatResult(
            raw=raw,
            finish_reason=choice["finish_reason"],
            prompt_tokens=usage["prompt_tokens"],
            completion_tokens=usage["completion_tokens"],
            reasoning_tokens=reasoning,
            output_tokens=output,
            cached_tokens=timings.get("cache_n", 0),
            prompt_ms=timings["prompt_ms"],
            predicted_ms=timings["predicted_ms"],
            wall_s=wall_s,
        )

    def close(self) -> None:
        self.http.close()
