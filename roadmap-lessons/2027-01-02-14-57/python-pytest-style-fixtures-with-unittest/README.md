# Pytest‑style Fixtures with unittest

## Problem to solve
When writing tests, you often need to create temporary data or objects that are used by many test cases. Without a systematic way to set up and tear down this shared state, test code becomes repetitive and fragile.

## Learning aim
Learn how to emulate pytest‑style fixtures using Python’s built‑in `unittest` framework: create reusable setup/teardown logic that isolates each test.

## Fundamentals
- `unittest.TestCase` provides `setUp` and `tearDown` methods that run before and after **each** test method.
- A *fixture* is any object or state prepared for a test.
- Isolation means no test can affect another’s outcome.

## Mental model
```
test input -> setUp (fixture) -> test body -> tearDown (cleanup) -> result
```

## How the code works
`src/example.py` defines a tiny `Calculator` class. The test class `TestCalculator` creates a fresh `Calculator` instance in `setUp` (the fixture) and discards it in `tearDown`. Each test method receives an isolated instance, guaranteeing that state changes in one test do not leak to another.

## Code map
- Implementation: `src/example.py`
- Tests: `tests/test_example.py`

## Evidence and sources
- Roadmap topic: *pytest fixtures and test isolation* – the lesson shows the same goal (reusable setup/teardown) using the standard library’s `unittest` instead of the external `pytest` package.

## Video storyboard
### Scene 1
**Narration:** "When you start a test suite, you often need the same object for many tests."
**Visual:** Diagram of a test runner calling `setUp` before each test.
**Code moment:** Highlight `def setUp(self):` in the test file.

### Scene 2
**Narration:** "`setUp` creates a fresh fixture, ensuring isolation."
**Visual:** Show two test methods each receiving their own `Calculator` instance.
**Code moment:** Highlight `self.calc = Calculator()` line.

### Scene 3
**Narration:** "After the test, `tearDown` cleans up any resources."
**Visual:** Arrow from test method to `tearDown` method.
**Code moment:** Highlight `def tearDown(self):` clearing the reference.

## Requirements
- Python 3.12 (standard library only)

## Run the example
```bash
python src/example.py
```
Expected output:
```
Calculator ready.
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```
Expected result (truncated):
```
test_addition (tests.test_example.TestCalculator) ... ok
test_subtraction (tests.test_example.TestCalculator) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```

## Expected result
The program prints a single line confirming the `Calculator` is ready, and the test suite reports all tests passing.

## Try changing it
- Modify `Calculator.add` to return the wrong value and watch the failing test.
- Add a new method `multiply` and a corresponding test, re‑using the fixture.

## Live source references
- Developer-roadmap topic: [selected topic](https://docs.pytest.org/en/stable/getting-started.html)
