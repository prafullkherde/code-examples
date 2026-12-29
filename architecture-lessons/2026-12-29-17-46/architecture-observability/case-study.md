Problem
We need to answer an operational question: "Are all requests (traces) completing each expected processing step?"

Context
A microservice emits JSON events containing a `trace_id` and a numeric `step`. Operators must quickly spot missing steps.

Decision
Implement an in‑memory correlator that groups events by `trace_id` and checks that steps form a contiguous sequence starting at 1.

Implementation
The `correlate_events` function (see src/example.py) builds a dict of steps per trace, sorts them, and compares to the expected range. It raises on malformed events.

Validation
Unit tests (tests/test_example.py) cover valid traces, gaps, mixed traces, and malformed input. Running the demo prints a JSON summary showing which traces are valid.

Trade-offs
Pros: No external dependencies, clear logic, easy to test.
Cons: Requires all events in memory, assumes steps start at 1 and are sequential.

Limitations
Not suited for high‑throughput streams, does not handle out‑of‑order arrival, and lacks persistence.
