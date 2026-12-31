## Problem to solve
Explain how to model system capacity using fixture data and derive bottleneck insights.

## Mental model
Think of each component as a pipe with a max throughput. The system capacity is the minimum of these throughputs under given load.

## Code map
- src/example.py – public function `capacity_report(fixture, load)`
- tests/test_example.py – unit tests

## Run
```bash
python -m src.example
```

## Validation
Run the unittest suite: `python -m unittest discover`.

## Trade-offs
Simple min‑based model is easy to understand but ignores queuing, concurrency, and dynamic scaling.

## Limitations
Assumes static capacities and linear scaling; not suitable for bursty traffic or auto‑scaling clusters.

## Video storyboard
### Scene 1
**Narration:** Introduce the need for explicit capacity assumptions.
**Visual:** Diagram of a multi‑service architecture with arrows indicating traffic flow.
**Code moment:** Show the `capacity_report` signature.
### Scene 2
**Narration:** Walk through computing the bottleneck with fixture data.
**Visual:** Table of component capacities and a highlighted minimum row.
**Code moment:** Display the `min` calculation in the function.
### Scene 3
**Narration:** Show validation via unit tests and a demo run.
**Visual:** Terminal output of tests passing and the demo report.
**Code moment:** Printout of the demo report from `__main__`.
