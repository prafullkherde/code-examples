Problem
A microservice team needs to evolve its public API without breaking existing clients.

Context
Contracts are expressed as JSON objects. Changes must be vetted for compatibility.

Decision
Implement a tiny validator and compatibility checker that enforce a subset of rules.

Implementation
See src/example.py – `validate_contract` ensures structural sanity; `is_compatible` applies removal and type‑change rules.

Validation
Running the demo prints True for both contracts and shows compatibility. Unit tests cover valid, invalid, compatible, and breaking scenarios.

Trade-offs
* Very limited schema expressiveness keeps code small.
* Manual rule definition may miss edge cases covered by full JSON Schema libraries.

Limitations
* No array support, no enum or pattern validation, and no versioning metadata.
