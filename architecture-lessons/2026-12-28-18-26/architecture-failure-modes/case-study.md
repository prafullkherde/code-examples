Problem
A service must remain responsive even when downstream calls fail or become slow. Uncontrolled retries can exhaust resources, while immediate failures degrade user experience.

Context
We need a lightweight, deterministic way to decide whether to retry, give up, or switch to a fallback. The environment restricts us to the Python standard library and no external state.

Decision
Implement a pure function ``evaluate_failure`` that checks two bounds: maximum attempts and total elapsed time. If the time bound is exceeded, the policy may optionally allow a fallback.

Implementation
See the ``implementation`` field: a function that inspects ``policy`` (max_attempts, timeout_seconds, fallback_allowed) and returns a boolean indicating if further work is permissible.

Validation
Unit tests in the ``tests`` field cover normal operation, exceeding attempt limits, timeout with fallback enabled, and timeout with fallback disabled. All tests pass.

Trade-offs
- **Pros**: Very easy to reason about, no side effects, fast, testable.
- **Cons**: No exponential back‑off, no error‑type discrimination, no real‑time measurement – it relies on the caller to supply elapsed time.

Limitations
Only works for synchronous code, assumes the caller tracks elapsed time, and cannot enforce circuit‑breaker semantics across multiple services.
