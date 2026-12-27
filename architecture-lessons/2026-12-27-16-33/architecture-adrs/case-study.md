Problem
A team needs to ensure every Architecture Decision Record includes all mandatory sections before it is stored.

Context
The ADRs are kept as dictionaries in a configuration system. Manual review is error‑prone.

Decision
Introduce a tiny validator function `validate_adr` that checks for the five required keys and returns missing‑section messages.

Implementation
The function iterates over `REQUIRED_KEYS` and builds a list of issues. It lives in `src/example.py` and includes a `__main__` demo with a good and a bad record.

Validation
Unit tests in `tests/test_example.py` confirm that a complete record yields an empty list and that a record missing four sections reports each one.

Trade-offs
* Very lightweight – no external dependencies.
* Only checks presence, not content quality.

Limitations
* Not a full schema validator; complex ADR structures need additional logic.
* Works only with in‑memory dicts, not with file parsing.
