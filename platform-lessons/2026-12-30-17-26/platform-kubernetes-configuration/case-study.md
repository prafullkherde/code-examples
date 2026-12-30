Problem
A small microservice needs to log its configuration without exposing passwords and must report its readiness to Kubernetes.

Context
The service reads a flat dictionary from environment variables. Some keys contain secrets (e.g., "db_secret"). Kubernetes expects a simple HTTP /ready endpoint that returns success only when essential config is present.

Decision
Implement a helper that masks any key containing the word "secret" and a health‑probe checker that validates required keys are present and non‑empty. Keep everything in the standard library and avoid external calls.

Implementation
The `process_config` function (see implementation) first calls `mask_secrets` to replace secret values with "***". It then calls `check_health` with a set of required keys. The demo script shows usage.

Validation
Unit tests in `tests/test_example.py` cover:
* proper masking of secret keys,
* successful health check when all required keys are present,
* failure when a required key is missing or empty.
All tests pass with `python -m unittest`.

Trade-offs
* Simple substring detection works for flat configs but misses nested secrets.
* Masking replaces the value entirely, losing the ability to audit the original secret.
* Health check only verifies presence, not correctness of values.

Limitations
* No recursion into nested structures.
* Case‑sensitive key handling beyond the "secret" substring.
* Not suitable for complex validation scenarios like type checking or regex patterns.
