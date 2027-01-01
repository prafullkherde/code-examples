## Problem to solve
We need a tiny lesson that shows how to evaluate a verification matrix – a table that maps requirements to checks, artifacts, owners and release decisions. The evaluator must report requirements that have no check (uncovered) and checks that failed their gate.

## Mental model
Think of the matrix as a list of rows. Each row has a *requirement* and a *status* ("pass" or "fail"). The evaluator scans the rows, collects requirements that never appear, and flags rows that failed.

## Code map
- **src/example.py** – public function `evaluate_matrix(matrix, required)` and a demo block.
- **tests/test_example.py** – unit tests using `unittest`.
- **README** – this document.
- **case_study.md** – short narrative.

## Run
```bash
python -m src.example   # runs the demo
python -m unittest discover -s tests
```

## Validation
The tests assert that uncovered requirements are listed and that failed rows are reported correctly.

## Trade-offs
The lesson is tiny and uses only lists/dicts, so it is easy to read but not suited for huge matrices or complex gating logic.

## Limitations
No file I/O, no external data sources, and no advanced validation (e.g., owner checks).

## Video storyboard
### Scene 1
**Narration:** "We introduce verification matrices and why uncovered requirements are risky." 
**Visual:** Simple table drawing with a missing row highlighted.
**Code moment:** Show a snippet of `evaluate_matrix` signature.

### Scene 2
**Narration:** "Run the evaluator on sample data and see uncovered and failed items." 
**Visual:** Terminal output with lists of issues.
**Code moment:** Demo block printing the result.

### Scene 3
**Narration:** "Explain how tests guarantee the logic works." 
**Visual:** Test code highlighted, green check marks.
**Code moment:** `unittest` assertion example.
