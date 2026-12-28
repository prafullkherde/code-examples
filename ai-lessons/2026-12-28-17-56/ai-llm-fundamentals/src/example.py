import math

# Fixture data for three example models
_MODEL_STATS = {
    "tiny-model": {"price_per_token": 0.00001, "throughput": 500, "base_latency": 0.05},
    "base-model": {"price_per_token": 0.00002, "throughput": 300, "base_latency": 0.1},
    "large-model": {"price_per_token": 0.00005, "throughput": 150, "base_latency": 0.2},
}

def estimate(tokens: int, model: str) -> dict:
    """Return an estimation of cost (USD) and latency (seconds) for a generation.

    Args:
        tokens: Number of output tokens to generate. Must be a non‑negative int.
        model: One of the keys in ``_MODEL_STATS``.

    Returns:
        dict with keys ``cost`` and ``latency``.

    Raises:
        ValueError: If ``tokens`` is negative or ``model`` unknown.
    """
    if not isinstance(tokens, int) or tokens < 0:
        raise ValueError("tokens must be a non‑negative integer")
    if model not in _MODEL_STATS:
        raise ValueError(f"unknown model {model!r}")
    stats = _MODEL_STATS[model]
    cost = tokens * stats["price_per_token"]
    # Simple linear latency model: base + tokens/throughput
    latency = stats["base_latency"] + tokens / stats["throughput"]
    # Round for readability
    return {"cost": round(cost, 6), "latency": round(latency, 3)}

if __name__ == "__main__":
    demo = estimate(200, "base-model")
    print(f"Estimate for 200 tokens on base-model: cost=${demo['cost']}, latency={demo['latency']}s")
