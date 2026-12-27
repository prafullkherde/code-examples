**Problem**
Students need to understand how Docker Compose isolates services on networks and how to programmatically verify that isolation.

**Context**
A teaching environment cannot run Docker, so we model the Compose file as a plain Python dictionary.

**Decision**
Provide a tiny pure‑Python helper that inspects the ``services`` section and checks the ``networks`` entry for exact matches.

**Implementation**
See `src/example.py`. The function handles both list and dict forms of the ``networks`` field and returns ``False`` for any malformed input.

**Validation**
Unit tests in `tests/test_example.py` cover typical, edge, and error cases. The demo in the module shows expected console output.

**Trade-offs**
- Simplicity vs. full Compose spec compliance.
- No external YAML parsing; callers must supply a dict.

**Limitations**
- Does not resolve external or default networks.
- Only exact single‑network matches are considered.
