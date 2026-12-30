**Problem**
A financial app must ensure that customer data never flows directly from the public web tier to the internal accounting database.

**Context**
The architecture includes three zones: Public (web), DMZ (API gateway), and Internal (database). Regulations require explicit trust definitions.

**Decision**
Implement a static trust‑boundary check that validates configuration files describing allowed zone‑to‑zone flows.

**Implementation**
Use the `is_trusted_flow` function to verify each declared flow. The function consults a dictionary mapping each zone to the zones it may contact.

**Validation**
Run unit tests that cover permitted and prohibited flows. In CI, the demo script prints results for a sample configuration.

**Trade-offs**
Simple static checks are easy to audit but cannot express conditional rules (e.g., time‑based access). They also require manual updates when the architecture evolves.

**Limitations**
Only direct, one‑hop relationships are evaluated; multi‑hop trust paths need a more sophisticated graph traversal not provided here.
