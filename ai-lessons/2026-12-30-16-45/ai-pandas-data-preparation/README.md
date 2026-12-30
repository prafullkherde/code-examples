## Problem to solve
We have a list of dicts representing rows of a table. The data may contain missing values, inconsistent types, and no trace of when it was processed. Before feeding it to an AI model we need a deterministic cleaning step that:
* fills missing values with sensible defaults,
* coerces strings to the expected types,
* records a provenance timestamp for every row.

## Mental model
Think of each record as a mutable object. The cleaning function walks the record, applies a schema (expected columns and types), substitutes defaults for ``None`` or missing keys, and finally adds a ``_processed_at`` field with an ISO‑8601 UTC timestamp. The operation is pure – given the same input it always yields the same output.

## Code map
* ``src/example.py`` – public ``clean_data`` function, helper ``_coerce`` and a tiny CLI demo.
* ``tests/test_example.py`` – unit tests covering happy path, missing fields, and type errors.
* ``case_study.txt`` – narrative of a realistic use‑case.

## Run
```bash
python -m src.example
```
The demo prints a reproducible data‑quality report for a synthetic dataset.

## Validation
Running the test suite must succeed:
```bash
python -m unittest discover -s tests
```
All tests pass → the implementation meets the contract.

## Trade-offs
* **No external libraries** – we rely only on the standard library, so performance is modest compared to a vectorised pandas solution.
* **Schema is hard‑coded** – extending to dynamic schemas requires extra code.
* **Timestamp granularity** – we use second resolution; finer granularity would need ``datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='milliseconds')``.

## Limitations
* Only flat records (no nested structures) are supported.
* Type coercion is limited to ``int``, ``float`` and ``str``.
* Missing values are replaced with static defaults; more complex imputation strategies are out of scope.

## Video storyboard
### Scene 1
**Narration**: "We often receive raw CSV‑like data with holes and type mismatches. Before an AI model sees it, we must clean it."
**Visual**: A messy spreadsheet with blanks and mixed‑type columns fades into a tidy table.
**Code moment**: Show the ``clean_data`` signature.
### Scene 2
**Narration**: "Our function walks each row, fills defaults, coerces types, and stamps when it ran."
**Visual**: Animated flowchart: record → missing‑check → type‑coerce → timestamp → clean record.
**Code moment**: Highlight the ``_coerce`` helper and the provenance line.
### Scene 3
**Narration**: "Running the demo yields a deterministic quality report, and the test suite guarantees correctness."
**Visual**: Terminal output of the demo and a green check‑mark from the test runner.
**Code moment**: Printout of the ``if __name__ == '__main__'`` block showing the report.
