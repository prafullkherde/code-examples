Problem
A small HR analytics team receives weekly CSV exports from an HRIS. The files contain optional columns, occasional blanks, and strings where numbers are expected. Their downstream churn‑prediction model crashes on malformed rows.

Context
The team cannot add heavyweight dependencies to their production environment; only the Python standard library is guaranteed. They need a reproducible cleaning step that also records when each row was processed for audit purposes.

Decision
Implement a pure‑Python function ``clean_data`` that applies a static schema, fills missing values with defaults, coerces types, and adds a UTC timestamp. The schema is kept simple (int, float, str) and hard‑coded because the HR export format changes rarely.

Implementation
See the ``src/example.py`` file. It defines ``_SCHEMA`` with defaults, a private ``_coerce`` helper, and the public ``clean_data`` function. The module also ships a deterministic demo that prints a quality report for synthetic records.

Validation
Unit tests in ``tests/test_example.py`` verify correct handling of:
* perfectly valid input,
* missing keys (defaults applied),
* values that cannot be coerced (fallback to defaults).
Running ``python -m unittest discover -s tests`` yields all green.

Trade-offs
* Simplicity vs. flexibility – the schema is static; extending it requires code changes.
* Performance – iterating Python dicts is slower than pandas vectorised ops, but acceptable for small weekly batches.
* No deep validation – nested structures are out of scope, keeping the implementation lightweight.

Limitations
* Only flat records with primitive types are supported.
* Coercion is limited to ``int``, ``float`` and ``str``.
* Timestamp precision is limited to seconds; high‑frequency pipelines would need a different approach.
