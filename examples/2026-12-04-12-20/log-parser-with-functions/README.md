# Log Parser with Functions

## Learning aim
Teach how to implement a simple text‑based log parser in Python using pure functions. The goal is to practice string handling, conversion, aggregation, and error handling without classes.

## Fundamentals
- **Parsing** – Splitting each line into fields and converting the second field to an integer.
- **Aggregation** – Summing visits per domain and a total of all visits.
- **Error handling** – Detecting malformed lines (wrong field count, non‑numeric or negative visits) and raising a clear exception.
- **Pure functions** – The implementation lives in a single function `parse_log` that receives an iterable of strings and returns a deterministic result, making it easy to test.

## How the code works
1. `parse_log` iterates over the provided lines, keeping a line counter for helpful error messages.
2. Each line is stripped and split on whitespace. If the line does not contain exactly two fields, a `ValueError` is raised.
3. The second field is parsed with `int`. If it cannot be parsed or is negative, a `ValueError` is raised.
4. Visits are accumulated in a dictionary keyed by domain. A separate `total` counter tracks the sum of all visits.
5. After processing all lines, the function returns a tuple `(visits_per_domain, total_visits)` where `visits_per_domain` is a dictionary `{domain: visits}`.

## Folder structure
```
lesson/
├─ src/
│  └─ example.py      # implementation
├─ tests/
│  ├─ __init__.py     # makes the folder a package
│  └─ test_example.py # unit tests
└─ README.md           # this file
```

## Requirements
- Python 3.11 or newer
- Only the Python standard library is used; no external dependencies or API keys are required.

## Run the example
```bash
python - <<'PY'
from src.example import parse_log
sample = [
    "example.com 10",
    "example.org 5",
    "example.com 3",
]
visits, total = parse_log(sample)
print("Visits per domain:", visits)
print("Total visits:", total)
PY
```

## Run the tests
```bash
python -m unittest discover -s tests
```

## Expected result
Running the example prints something like:
```
Visits per domain: {'example.com': 13, 'example.org': 5}
Total visits: 18
```
The test suite finishes with `OK` indicating that normal parsing works and that malformed input raises the expected exceptions.

## Try changing it
- Modify `parse_log` to ignore lines that start with `#` (comments).
- Return the domains sorted alphabetically instead of a plain dict.
- Extend the parser to handle a third optional field, e.g., a status code.

---
**Upstream repository:** https://github.com/inancgumus/learngo
**Selected folder:** https://github.com/inancgumus/learngo/tree/master/25-functions/exercises/rewrite-log-parser-using-funcs

## Phase 1 source references
- Repository: [inancgumus/learngo](https://github.com/inancgumus/learngo)
- Selected source folder: [`25-functions/exercises/rewrite-log-parser-using-funcs`](https://github.com/inancgumus/learngo/tree/master/25-functions/exercises/rewrite-log-parser-using-funcs)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
