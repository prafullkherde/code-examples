Problem
A fintech startup struggled with overlapping data definitions: multiple teams stored customer addresses independently, leading to sync bugs.

Context
The architecture used micro‑services, each owning its own bounded context. No automated guard existed to ensure a single owner per entity.

Decision
Introduce a lightweight context‑map validator that runs in CI. It checks that every entity has exactly one owner and that all declared relationships reference existing contexts.

Implementation
Implemented `validate_context_map` in `src/example.py`. The function parses a plain dictionary, verifies unique owners via `_has_unique_owners`, and ensures relations point to declared contexts via `_relations_reference_valid_contexts`. A demo in the module prints validation results for a good and a bad map.

Validation
Added three unittest cases: a happy path, a map missing an entity owner, and a map referencing an unknown context. CI runs `python -m unittest discover` and fails on the broken maps.

Trade-offs
The validator is simple and fast, suitable for early‑stage projects. It does not detect circular dependencies or version mismatches, which would require a more sophisticated model.

Limitations
Only in‑memory dictionary structures are supported; integration with external schema files or graphical tools would need extra code. The rule set is fixed – extending it means writing additional helper functions.
