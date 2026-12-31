Problem
Extract hostnames from a Kubernetes Ingress without external dependencies.

Context
A teaching module needed a concrete example of navigating nested data structures typical in cloud configs.

Decision
Implement a pure‑Python function using only the standard library, focusing on graceful handling of missing or malformed sections.

Implementation
`extract_hosts` checks types, walks `spec.rules`, collects string `host` values, and raises `TypeError` for non‑dict inputs.

Validation
Unit tests cover normal ingress, missing rules, malformed rules list, and wrong input type, all passing.

Trade-offs
The solution is simple and fast but does not perform full schema validation; it assumes typical Kubernetes structures.

Limitations
It only extracts top‑level `host` fields and ignores advanced Ingress features like wildcard hosts or TLS settings.
