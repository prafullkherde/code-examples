## Problem to solve
Explain how token count, temperature, sampling, hallucination, latency, and model trade‑offs affect LLM usage. Provide a tiny tool that, given a token count and a model name, estimates the monetary cost and expected latency using static fixture data.

## Mental model
Think of an LLM call as a simple linear equation: cost = tokens × price_per_token, latency = base_latency + tokens ÷ throughput. Different models have different prices and speeds; higher temperature or more sampling does not change cost but can affect hallucination risk.

## Code map
- **src/example.py** – public function `estimate(tokens: int, model: str) -> dict` and a demo block.
- **tests.py** – unit tests for valid and invalid inputs.

## Run
```bash
python -m src.example
```
The demo prints an example estimation.

## Validation
Run the tests:
```bash
python -m unittest discover -v
```
All tests should pass.

## Trade-offs
| Model | Price/token | Throughput (tok/s) | Hallucination risk |
|-------|-------------|-------------------|--------------------|
| tiny‑model | $0.00001 | 500 | Low |
| base‑model | $0.00002 | 300 | Medium |
| large‑model | $0.00005 | 150 | High |
Choosing a cheaper, faster model reduces cost and latency but may increase hallucinations.

## Limitations
- Uses static fixture data; real API prices and latencies change.
- Does not model temperature, top‑p, or other sampling params.
- No network calls, so it cannot verify actual model behaviour.

## Video storyboard
### Scene 1
**Narration**: "When you call an LLM you pay per token and wait for it to generate.
**Visual**: Diagram showing a user sending a prompt, tokens counting, and a clock ticking.
**Code moment**: `estimate(150, "tiny-model")` returns cost and latency.
### Scene 2
**Narration**: "Different models have different prices and speeds.
**Visual**: Table comparing tiny, base, and large models.
**Code moment**: Loop over models and print their estimates.
### Scene 3
**Narration**: "Pick the right model for your budget and risk tolerance.
**Visual**: Decision flowchart.
**Code moment**: Conditional logic selecting a model based on max cost.
