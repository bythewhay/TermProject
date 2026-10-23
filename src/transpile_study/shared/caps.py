"""Generation-cap simulation shared by the pilot and the analysis."""


def simulate_cap(call: dict, cap: int) -> tuple[float, bool]:
    """Seconds a call would take under a lower generation cap, and whether it would be truncated.

    A call longer than the cap is cut at the cap at its own average decode rate. That rate includes
    the slower decoding late in long traces, so the estimate is slightly high.
    """
    seconds = (call["prompt_ms"] + call["predicted_ms"]) / 1000
    n = call["completion_tokens"]
    if n <= cap:
        return seconds, False
    return (call["prompt_ms"] + call["predicted_ms"] * cap / n) / 1000, True
