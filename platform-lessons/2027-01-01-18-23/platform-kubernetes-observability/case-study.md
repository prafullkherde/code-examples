Problem
A team needs to quickly detect when a Kubernetes rollout is stuck or failing without querying the API server directly.

Context
Only static rollout status data is exported to logs. Engineers must write a script that reads this data and reports health.

Decision
Represent the rollout as a plain dictionary and write a pure‑Python function that validates required fields, compares replica counts, and checks condition statuses.

Implementation
See `src/example.py`. The function `analyze_rollout` raises on malformed input, returns a dict with a boolean ``healthy`` flag and a list of issue strings.

Validation
Unit tests in `tests/test_example.py` cover healthy rollouts, missing replicas, failing conditions, and malformed input.

Trade-offs
* Simplicity and zero external dependencies.
* Limited to the fields we model; real rollouts have many more condition types.
* No live cluster interaction, which keeps the script safe for offline analysis.

Limitations
* Requires the caller to supply correctly shaped data.
* Does not handle custom resources or advanced timeout logic.
