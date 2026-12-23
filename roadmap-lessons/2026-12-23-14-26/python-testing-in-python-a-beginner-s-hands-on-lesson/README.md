# Testing in Python: A Beginner's Hands‑On Lesson

## Problem to solve
Developers often write code without verifying its behavior. When a function contains a subtle bug, the program may crash later or produce wrong results, leading to wasted time debugging in production. This lesson shows how to add automated tests so you can catch mistakes early.

## Learning aim
Learn how to write simple unit tests using Python's built‑in `unittest` framework, run them, and interpret the results.

## Fundamentals
- **Unit test** – a small, isolated check of a single function or method.
- **Test case** – a class derived from `unittest.TestCase` containing test methods.
- **Assertion** – an `assert*` method that verifies a condition (e.g., `assertEqual`).
- **Test runner** – the code that discovers and executes test cases (`python -m unittest`).

## Mental model
```
function input  ->  test case (assertions)  ->  pass/fail result
```
The test supplies known inputs, the assertions compare the actual output to the expected one, and the runner reports success or failure.

## How the code works
1. **src/example.py** defines a tiny utility function `is_palindrome` that returns `True` when a string reads the same backward.
2. **tests/test_example.py** creates a `unittest.TestCase` subclass with several methods, each providing different inputs and asserting the expected boolean result.
3. Running the module directly (`python src/example.py`) demonstrates the function.
4. Running the test suite (`python -m unittest discover -s tests -v`) executes all test methods and reports a clear pass/fail summary.

## Code map
- Implementation: `src/example.py`
- Tests: `tests/test_example.py`

## Evidence and sources
- Roadmap syllabus topic: *Testing* – the lesson follows the roadmap’s goal of introducing systematic testing using the standard library.
- No external project reference was provided, so the lesson builds a self‑contained example.

## Video storyboard
### Scene 1
**Narration**: "We start with a simple problem – checking whether a word is a palindrome."
**Visual**: Show the function signature `def is_palindrome(s: str) -> bool:` highlighted in the editor.
**Code moment**: Display the implementation of `is_palindrome`.

### Scene 2
**Narration**: "Now we write a unit test that feeds known inputs and asserts the expected outcomes."
**Visual**: Show the test class with methods `test_even_palindrome`, `test_odd_palindrome`, and `test_not_palindrome`.
**Code moment**: Highlight an `assertTrue` and an `assertFalse` line.

### Scene 3
**Narration**: "Running the test suite instantly tells us if our function works for all cases."
**Visual**: Terminal output of `python -m unittest discover -s tests -v` showing green "OK".
**Code moment**: Show the final summary line `Ran 3 tests in 0.000s
OK`.

## Requirements
- Python 3.12 (or any 3.x version)
- No third‑party packages required

## Run the example
```bash
python src/example.py
```
Expected output:
```
'Racecar' is a palindrome: True
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```
Expected result (all tests pass):
```
test_even_palindrome (tests.test_example.TestIsPalindrome) ... ok
test_not_palindrome (tests.test_example.TestIsPalindrome) ... ok
test_odd_palindrome (tests.test_example.TestIsPalindrome) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

## Expected result
The function correctly identifies palindromes, and the test suite reports **OK** indicating all assertions succeeded.

## Try changing it
- Modify `is_palindrome` to ignore case and spaces, then add a new test like `assertTrue(is_palindrome('A man a plan a canal Panama'))`.
- Introduce a bug (e.g., return `False` always) and watch the test runner highlight the failing test.

---

**Enjoy testing!**

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/testing@WQOYjuwKIWB2meea4JnsV.md)
