## Problem to solve
Explain how to programmatically assess a Kubernetes rollout status and identify common failure signals using only Python's standard library.

## Mental model
A rollout can be represented as a dictionary containing replica counts and conditions. By comparing desired vs. available replicas and inspecting condition messages we can infer health.

## Code map
- `src/example.py` – public function `analyze_rollout`
- `tests/test_example.py` – unit tests for valid/invalid inputs
- `README.md` – this document

## Run
```bash
python -m src.example
```

## Validation
Run the test suite:
```bash
python -m unittest discover -s tests
```

## Trade-offs
* Simple dictionary model – easy to understand but not a full Kubernetes client.
* No external dependencies – works in restricted environments.
* Limited to the fields we check; real clusters expose more data.

## Limitations
* Accepts only a very specific dict shape.
* Does not contact a live cluster.
* No handling of advanced conditions like `ProgressDeadlineExceeded`.

## Video storyboard
### Scene 1
**Narration**: "We start with a rollout description – desired, ready, and updated replica counts."
**Visual**: Show a JSON snippet of a rollout status.
**Code moment**: `status = {"desired":3,"ready":2,"updated":2,"conditions":[{"type":"Available","status":"True"}]}`
### Scene 2
**Narration**: "Our function compares the numbers and flags missing replicas."
**Visual**: Highlight the comparison logic.
**Code moment**: `if status["ready"] < status["desired"]: issues.append("Not all replicas ready")`
### Scene 3
**Narration**: "The result tells us if the rollout is healthy and lists any issues."
**Visual**: Show the returned dictionary.
**Code moment**: `{'healthy': False, 'issues': ['Not all replicas ready']}`
