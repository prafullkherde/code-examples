# Introduction to Unit Testing with unittest

## Learning aim
Learn how to write simple unit tests in Python using the built‑in **unittest** framework, understand test discovery, and run tests from the command line.

## Fundamentals
- A test case is a subclass of `unittest.TestCase`.
- Test methods must start with `test_`.
- Use assertion methods like `assertEqual`, `assertTrue`, `assertRaises`.
- Tests are discovered automatically when placed in files matching `test_*.py` or `*_test.py` inside a test directory.

## How the code works
`src/example.py` contains a tiny `Calculator` class with basic arithmetic methods. The test suite in `tests/test_example.py` creates a `TestCalculator` class that checks each method works as expected. The `unittest` runner collects all test cases and reports success or failure.

## Requirements
- Python 3.12 (or any recent 3.x version)
- No third‑party packages; only the standard library.

## Run the example
```bash
python src/example.py
```
You should see a short demonstration of the `Calculator` class in action.

## Run the tests
```bash
python -m unittest discover -s tests -v
```
The `-v` flag makes the output verbose so you can see each test name.

## Expected result
```
test_add (tests.test_example.TestCalculator) ... ok
test_divide (tests.test_example.TestCalculator) ... ok
test_multiply (tests.test_example.TestCalculator) ... ok
test_subtract (tests.test_example.TestCalculator) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

## Try changing it
- Modify `Calculator.add` to return an incorrect result and rerun the tests – one will fail.
- Add a new method `power` to `Calculator` and write a corresponding test.
- Experiment with `assertRaises` by testing division by zero.

---

This lesson demonstrates the core ideas of writing and running unit tests without any external dependencies.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/pytest@3FDwJpesfelEyJrNWtm0V.md)
