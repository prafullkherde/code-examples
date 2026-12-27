## Problem to solve
Validate an Architecture Decision Record (ADR) represented as a Python dictionary, ensuring required sections are present.

## Mental model
An ADR is a structured record with keys: `context`, `options`, `decision`, `consequences`, and `evidence`. Missing any key is a problem.

## Code map
`src/example.py` – `validate_adr(record)` returns a list of missing‑section messages.
`tests/test_example.py` – unit tests for valid and invalid records.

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
* Simple dictionary validation – no schema library, minimal dependencies.
* Limited to the five required sections; additional metadata is ignored.

## Limitations
* Does not parse ADR files; works only with in‑memory dictionaries.
* No deep validation of section contents.

## Video storyboard
### Scene 1
**Narration**: "We need a quick way to check that an ADR contains all mandatory parts."
**Visual**: Diagram of an ADR box split into five sections.
**Code moment**: Show the `REQUIRED_KEYS` tuple.
### Scene 2
**Narration**: "The validator walks the record and reports any missing sections."
**Visual**: Animation of a checklist being filled.
**Code moment**: Display the loop that builds the `issues` list.
### Scene 3
**Narration**: "Running the test suite proves the validator works for good and bad records."
**Visual**: Terminal output with green and red test results.
**Code moment**: Show the `unittest` class with two test methods.
