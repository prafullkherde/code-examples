**Problem**
A legacy monolith needs to be broken into micro‑services. The team wants to migrate piece by piece, keeping the ability to roll back any slice that fails.

**Context**
The migration is expressed as a list of "slices". Each slice knows which earlier slices it depends on and how to undo its changes. Before any slice is executed, the plan must be verified to avoid runtime surprises.

**Decision**
Implement a lightweight validator that runs entirely in‑process, using only the Python standard library. It checks ordering, dependencies, and rollback presence.

**Implementation**
The validator lives in `src/example.py`. It defines a public `validate_migration_plan` function and two private helpers (`_check_dependencies`, `_check_rollback`). A small demo prints the result for a hard‑coded valid plan.

**Validation**
The `tests` package contains a `unittest` suite that covers:
- a correct plan
- a missing dependency
- an empty rollback command
- a malformed slice dictionary
- a non‑list input
All tests pass, confirming the validator behaves as expected.

**Trade-offs**
- **Pros**: No external dependencies, fast validation, easy to embed in CI pipelines.
- **Cons**: Only supports linear or simple explicit‑dependency plans; complex DAGs would need a full topological sort algorithm.

**Limitations**
- Does not execute migration or rollback commands.
- Relies on exact string identifiers; no fuzzy matching.
- Input must be a list of dicts; other collection types are rejected.
