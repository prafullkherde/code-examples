Problem
A product team needs to budget LLM usage for a chatbot that replies with up to 250 tokens per turn.

Context
The team can choose between three in‑house models with known price‑per‑token and throughput values (see fixture data). They must stay under $0.01 per response while keeping latency under 1 second.

Decision
Use the provided `estimate` function to evaluate each model for 250 tokens and pick the cheapest model that meets the latency target.

Implementation
```python
from src.example import estimate

max_tokens = 250
candidates = []
for model in ["tiny-model", "base-model", "large-model"]:
    info = estimate(max_tokens, model)
    if info["latency"] <= 1.0 and info["cost"] <= 0.01:
        candidates.append((model, info))
print(candidates)
```
The output shows that `tiny-model` meets both constraints with cost $0.0025 and latency 0.55 s.

Validation
Running the snippet confirms the selection. Unit tests in `tests.py` also verify that `estimate` returns correct numbers for known inputs.

Trade-offs
- **Tiny model**: lowest cost and latency, but may have higher hallucination risk and lower language capability.
- **Base model**: moderate cost/latency, balanced performance.
- **Large model**: best language quality, but double the cost and slower, potentially exceeding latency budgets.
Choosing the tiny model saves money and time but may require additional prompting engineering to mitigate hallucinations.

Limitations
The estimation ignores temperature, top‑p, and context length, all of which affect real‑world cost and latency. Fixture data may become outdated as model pricing changes.
