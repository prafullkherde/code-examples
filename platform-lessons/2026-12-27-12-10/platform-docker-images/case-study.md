Problem
We need a reproducible way to generate Docker image tags for CI pipelines without relying on external tools.

Context
A CI job builds a container and must push it with a tag that reflects the source version. Human error in typing tags leads to mismatched images.

Decision
Create a tiny Python helper that validates the repository name and version format and returns the canonical ``name:version`` string. Keeping the logic in pure Python ensures it works in any environment without Docker installed.

Implementation
The function `make_tag` lives in `src/example.py`. It uses two regular expressions:
* ``^[A-Za-z0-9_-]+$`` for the repository name.
* ``^\d+\.\d+$`` for a simple ``major.minor`` version.
If validation fails, a ``ValueError`` is raised; otherwise the formatted tag is returned.

Validation
Unit tests in ``tests/test_example.py`` cover:
* Correct tags for typical inputs.
* Rejection of names with spaces or special characters.
* Rejection of version strings that are not ``X.Y``.
All tests pass with ``python -m unittest discover``.

Trade-offs
* The validation is stricter than Docker’s official specification, which allows more characters and tag formats. This simplicity aids learning but would need to be relaxed for production use.
* No external dependencies keep the helper lightweight, but we lose advanced features like semantic‑version parsing.

Limitations
* Only supports ``major.minor`` numeric versions; pre‑releases, build metadata, or ``latest`` tags are out of scope.
* Does not interact with Docker itself – it only constructs strings.
