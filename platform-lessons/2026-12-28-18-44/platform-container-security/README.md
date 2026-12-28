## Problem to solve
Learn how to protect sensitive information in containerized applications by masking secrets before logging or exposing data structures.

## Mental model
Treat a dictionary of configuration values as a container. Identify keys that hold secrets and replace their values with a placeholder, preserving the rest of the data.

## Code map
- `src/example.py` – public function `mask_secrets`
- `if __name__ == '__main__'` – tiny demo
- `tests/test_example.py` – unit tests using `unittest`

## Run
```bash
python -m src.example   # demo
python -m unittest discover -s tests
```

## Validation
The test suite checks that secret keys are masked, non‑secret keys stay untouched, and that invalid inputs raise `TypeError`.

## Trade-offs
- **Simplicity vs. flexibility** – The implementation only works with flat dictionaries; nested structures require additional logic.
- **Performance** – O(n) scan is cheap for typical config sizes; for very large maps a streaming approach could be considered.
- **Security** – Masking prevents accidental exposure in logs, but the original secrets remain in memory; a true secret‑management system would evict them from process space.

## Limitations
- No support for nested dictionaries or other container types.
- Secret keys must be provided exactly; case‑insensitive matching is not performed.
- Does not interact with external secret stores.

## Video storyboard
### Scene 1
**Narration**: "When containers run, they often carry environment variables that include passwords or tokens. Accidentally printing those can leak secrets."
**Visual**: Diagram of a container with a config file, a log line showing a password.
**Code moment**: Show a dictionary with a password key being printed.
### Scene 2
**Narration**: "We can protect ourselves by replacing secret values with a placeholder before any logging occurs."
**Visual**: Animation of the password value turning into "***".
**Code moment**: Call to `mask_secrets` and the resulting dict displayed.
### Scene 3
**Narration**: "Our small helper works on any flat dictionary and is easy to test."
**Visual**: Test runner output with green checks.
**Code moment**: `unittest` output showing all tests passing.
