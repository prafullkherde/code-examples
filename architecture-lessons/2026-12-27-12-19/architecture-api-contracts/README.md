## Problem to solve
Define and validate API contracts to ensure backward compatibility and detect breaking changes.

## Mental model
Think of an API contract as a JSON schema describing request and response shapes. Compatibility rules compare old and new schemas.

## Code map
src/example.py – contract validator and demo
tests/test_example.py – unit tests using unittest

## Run
```bash
python -m src.example
```

## Validation
Run the test suite:
```bash
python -m unittest discover -s tests
```

## Trade-offs
* Simple schema subset – easy to read, but not full JSON Schema.
* No external libraries – limited validation power.

## Limitations
* Supports only objects with string, number, boolean, null, and nested objects.
* Arrays are not handled.

## Video storyboard
### Scene 1
**Narration**: Introduce the need for contract validation.
**Visual**: Diagram of two services exchanging JSON.
**Code moment**: Show `validate_contract` signature.
### Scene 2
**Narration**: Explain compatibility rules.
**Visual**: Table of compatible vs breaking changes.
**Code moment**: Show `is_compatible` logic.
### Scene 3
**Narration**: Run demo and tests.
**Visual**: Terminal output.
**Code moment**: Show `if __name__ == '__main__'` demo.
