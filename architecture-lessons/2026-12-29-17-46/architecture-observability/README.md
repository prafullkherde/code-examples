## Problem to solve
Learn how to correlate logs, metrics, and traces using a correlation ID and validate that a trace is continuous.

## Mental model
Each event carries a `trace_id` and a sequential `step`. A valid trace has steps 1..N without gaps.

## Code map
- `src/example.py` – public `correlate_events`
- `tests/test_example.py` – unit tests

## Run
```bash
python -m src.example
python -m unittest discover -s tests
```

## Validation
The demo prints a summary of valid and broken traces.

## Trade-offs
Simple in‑memory data, no external storage; good for teaching but not production‑ready.

## Limitations
Only works with ordered input lists; no time‑window handling.

## Video storyboard
### Scene 1
**Narration**: "We receive a stream of events with trace IDs."
**Visual**: List of JSON‑like event dicts scrolling.
**Code moment**: `events = [{"trace_id": "a", "step": 1}, ...]`
### Scene 2
**Narration**: "Our function groups by trace ID and checks step continuity."
**Visual**: Grouped boxes showing missing steps highlighted.
**Code moment**: `correlate_events(events)`
### Scene 3
**Narration**: "The result tells us which traces are healthy."
**Visual**: Table with trace IDs and status.
**Code moment**: `print(summary)`
