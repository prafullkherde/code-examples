**Problem**
A team needed a quick sanity‑check for the two most critical fields of a Kubernetes Deployment before committing YAML to source control.

**Context**
Only replica count and container image were variable; everything else was static in their CI pipeline. They wanted a pure‑Python helper that could be run locally without any external dependencies.

**Decision**
Implement a tiny function that validates the inputs and returns a dictionary. Keep it standard‑library‑only and expose a simple CLI demo.

**Implementation**
The `summarize_deployment` function performs type and value checks and returns `{"replicas": ..., "image": ...}`. A `__main__` block prints a JSON‑formatted example.

**Validation**
Unit tests cover valid data and each failure mode (negative replicas, wrong types, empty image). Running `python -m unittest discover -s tests` yields all green.

**Trade-offs**
- **Pros:** Extremely lightweight, no external packages, instant feedback.
- **Cons:** Not a full manifest generator; callers must add other fields manually.

**Limitations**
The helper does not handle advanced Deployment features such as selectors, strategy, or resource limits, and it assumes the caller will integrate the dictionary into a larger templating process.
