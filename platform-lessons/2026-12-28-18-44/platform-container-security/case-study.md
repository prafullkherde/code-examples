Problem
A microservice needed to log its configuration for debugging, but the logs accidentally contained database passwords.

Context
The service runs in Docker containers and receives its settings via environment variables packaged into a flat dictionary.

Decision
Introduce a tiny utility that masks known secret keys before any log statement. The utility must be pure Python, no external dependencies, and easy to test.

Implementation
Implemented `mask_secrets` in `src/example.py`. It copies the input dict and replaces values for supplied secret keys with "***". A demonstration prints a masked config when run as a script.

Validation
Unit tests in `tests/test_example.py` verify correct masking, non‑interference for unrelated keys, and proper error handling for bad inputs. All tests pass.

Trade-offs
- Simplicity: works only with flat dictionaries; deeper structures need a recursive version.
- Security: masks only when explicitly called; developers must remember to use it before logging.
- Performance: negligible for typical config sizes.

Limitations
Does not handle nested configs, case‑insensitive key matching, or automatic secret discovery. It also does not erase the original secret from memory.
