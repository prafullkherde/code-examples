# Doctest: Embedded Testing in Docstrings

## Problem to solve
Developers often write example code in docstrings to illustrate usage, but those examples are rarely verified. When the implementation changes, the examples can become outdated, leading to confusing documentation and wasted time debugging false expectations.

## Learning aim
Learn how to embed executable tests directly in docstrings using Python's standard library `doctest` module, and how to run them automatically.

## Fundamentals
- `doctest` scans docstrings for lines that start with `>>>`.
- It executes the code after the prompt and compares the actual output to the text that follows.
- `doctest.testmod()` runs all such tests in the current module.
- Failures are reported with a clear diff of expected vs actual output.

## Mental model
```
source code -> doctest extracts examples -> executes examples -> compares output -> reports success/failure
```

## How the code works
1. `src/example.py` defines a simple utility function `factorial`.
2. The function's docstring contains several interactive examples.
3. When the module is executed as a script, `doctest.testmod()` is called, which:
   - Finds the docstring examples.
   - Runs each example in an isolated namespace.
   - Checks that the printed result matches the expected text.
4. If all examples pass, a concise success message is printed; otherwise a detailed failure report appears.

## Code map
- Implementation: `src/example.py`
- Unit tests (using `unittest`): `tests/test_example.py`

## Evidence and sources
- Roadmap syllabus topic: https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/doctest@aVclygxoA9ePU5IxaORSH.md – describes the purpose and basic usage of `doctest`.
- The lesson demonstrates the problem of unverified examples and provides a concrete solution using the standard library.

## Video storyboard
### Scene 1
**Narration**: "We often write usage examples in docstrings, but how can we be sure they stay correct?"
**Visual**: Show a Python file with a function and a docstring containing `>>> factorial(5)`.
**Code moment**: Highlight the docstring lines starting with `>>>`.

### Scene 2
**Narration**: "The `doctest` module reads those lines, runs the code, and checks the output automatically."
**Visual**: Animation of `doctest.testmod()` scanning the file and executing examples.
**Code moment**: Show `if __name__ == "__main__": import doctest; doctest.testmod()`.

### Scene 3
**Narration**: "Run the script and see a clean success report, or a helpful diff when something breaks."
**Visual**: Terminal output displaying `*** Test Passed` or a failure report.
**Code moment**: Show the command `python src/example.py` and its output.

## Requirements
- Python 3.12 (or any recent version supporting the standard library).
- No third‑party packages.

## Run the example
```bash
python src/example.py
```
Expected output (when all doctests pass):
```
1 items passed all tests:
   3 tests in src.example.factorial
*** OK
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Expected result
All unit tests pass, confirming that the `factorial` function behaves correctly and that the doctest examples are valid.

## Try changing it
- Modify the expected output in a docstring line (e.g., change `120` to `24`).
- Re‑run `python src/example.py` and observe the failure report.
- Fix the docstring or the implementation and see the tests succeed again.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/doctest@aVclygxoA9ePU5IxaORSH.md)
