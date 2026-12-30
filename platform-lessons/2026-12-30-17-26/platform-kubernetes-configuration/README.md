## Problem to solve
Create a tiny lesson that shows how to handle Kubernetes‑style configuration in Python: mask secret values and provide a simple health‑probe check.

## Mental model
Configuration is a flat dictionary. Keys that contain the word "secret" are sensitive and should be obscured before logging or exposing. A health probe validates that required keys exist and have non‑empty values.

## Code map
- `src/example.py` – public function `process_config(config: dict, required: set[str]) -> tuple[dict, bool]`
- `if __name__ == '__main__'` demo prints masked config and health status.
- `tests/test_example.py` – unit tests for normal and edge cases.

## Run
```bash
python -m src.example
``` 
Runs the demo.

## Validation
```bash
python -m unittest discover -s tests
``` 
All tests must pass.

## Trade-offs
* Simple string matching for secrets – works for flat configs but not nested structures.
* No external dependencies – pure stdlib, easy to run anywhere.
* Limited validation – only checks presence and non‑emptiness, not type or format.

## Limitations
* Does not recurse into nested dictionaries.
* Secret detection is case‑sensitive and relies on the word "secret".
* Health probe logic is minimal; real probes may need more checks.

## Video storyboard
### Scene 1
**Narration**: "We often need to log configuration without leaking passwords."
**Visual**: Split screen showing a raw dict on the left and a masked version on the right.
**Code moment**: `masked = mask_secrets(config)`

### Scene 2
**Narration**: "Kubernetes health probes simply verify required fields are present."
**Visual**: Checklist animation ticking off required keys.
**Code moment**: `healthy = check_health(masked, required)`

### Scene 3
**Narration**: "Putting it together gives us a safe config printer and a quick health check."
**Visual**: Terminal run‑through of the demo script.
**Code moment**: `if __name__ == '__main__': ...`
