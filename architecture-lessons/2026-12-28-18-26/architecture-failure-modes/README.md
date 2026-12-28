## Problem to solve
Design a simple failure‑handling policy that decides whether an operation should be allowed to retry or fall back based on a bounded number of attempts and a timeout.

## Mental model
Think of a guard at a door. The guard counts how many times you’ve knocked (attempts) and watches the clock (elapsed time). If you exceed the allowed knocks or linger too long, the guard either stops you or directs you to a fallback path.

## Code map
- `evaluate_failure(policy, attempts, elapsed)` – core decision function
- `main()` – tiny demo that shows success, timeout and fallback scenarios

## Run
```bash
python -m src.example
```

## Validation
Run the unit test suite:
```bash
python -m unittest discover -s tests
```
All tests must pass.

## Trade-offs
- **Simplicity vs realism** – The policy is intentionally minimal; real systems need exponential back‑off, jitter, circuit‑breakers, etc.
- **No external state** – All decisions are pure function calls, which makes testing easy but omits context like load or error type.
- **Standard‑library only** – Guarantees portability but prevents use of richer retry libraries.

## Limitations
- No asynchronous handling.
- No integration with logging or metrics.
- Timeout is supplied by the caller; the function does not measure real time.

## Video storyboard
### Scene 1
**Narration:** "We start with a request that may fail."
**Visual:** Diagram of a client calling a service, showing a single attempt.
**Code moment:** `evaluate_failure(policy, 1, 0.1)` returns `True`.

### Scene 2
**Narration:** "When the request exceeds the retry limit, the guard stops further attempts."
**Visual:** Counter reaches the max attempts limit and a red stop sign appears.
**Code moment:** `evaluate_failure(policy, 5, 0.2)` returns `False`.

### Scene 3
**Narration:** "If the timeout is hit but a fallback is allowed, we switch to a safe path."
**Visual:** Clock hits the limit, then a side‑road labeled “fallback” lights up.
**Code moment:** `evaluate_failure(policy, 2, 5.0)` returns `True` (fallback path).
