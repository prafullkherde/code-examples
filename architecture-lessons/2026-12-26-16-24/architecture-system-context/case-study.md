Problem
A small fintech team needed a clear, shared understanding of how their new InvoiceService interacted with external actors and internal containers, without drawing diagrams.

Context
The team already used the C4 model for architecture discussions but lacked a lightweight, code‑centric way to capture the System Context layer. They wanted something that could be version‑controlled and automatically validated.

Decision
Create a tiny Python library that accepts a static specification (actors, containers, relationships) and produces a deterministic textual summary. The library would be pure standard‑library, easy to run in CI, and accompanied by unit tests.

Implementation
Implemented in ``src/example.py`` as the public function ``summarize_context``. The function validates input, sorts containers and relationships for deterministic output, and returns a multi‑line string. A demonstration block prints the summary for a fixture.

Validation
Unit tests in ``tests/test_example.py`` verify the exact output order and that missing keys raise ``ValueError``. Running ``python -m unittest discover`` yields all green tests, confirming correctness.

Trade-offs
- **Pros**: No external dependencies, deterministic output, easy CI integration.
- **Cons**: Only static data; does not generate visual diagrams, which may still be needed for presentations.

Limitations
The model cannot infer actors or containers from code; it relies on manually maintained specification dictionaries. It also does not support multiple systems in a single spec.
