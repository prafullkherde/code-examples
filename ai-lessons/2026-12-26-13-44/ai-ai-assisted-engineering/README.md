## Problem to solve
Create a simple utility that computes the factorial of a non‑negative integer using a clear, testable public function.

## Mental model
Factorial is defined recursively: `n! = n * (n-1)!` with base case `0! = 1`. The implementation will guard against negative inputs and use an iterative loop for clarity.

## Code map
- **src/example.py** – public function `factorial(n: int) -> int`
- **tests/test_example.py** – unit tests covering typical, edge, and error cases
- **README** – this document
- **case_study.md** – narrative of an AI‑assisted development session

## Run
```bash
python -m src.example
```
The module prints a demonstration of `factorial(5)`.

## Validation
Run the test suite with:
```bash
python -m unittest discover -s tests
```
All tests must pass (exit code 0).

## Trade-offs
- Iterative implementation avoids recursion depth limits.
- No external libraries keep the code portable.
- Input validation adds a tiny runtime cost but improves safety.

## Limitations
- Only handles integers that fit in Python's arbitrary‑precision `int`.
- Does not support fractional or negative factorials (Gamma function).

## Video storyboard
### Scene 1
**Narration:** "We start with the classic factorial problem and outline the mathematical definition." 
**Visual:** Show the formula `n! = n × (n‑1)!` with a base case highlighted.
**Code moment:** Highlight the function signature `def factorial(n: int) -> int:`.

### Scene 2
**Narration:** "Next we implement input validation and the iterative loop, explaining each step." 
**Visual:** Flowchart of the loop iterating from 1 to n.
**Code moment:** Highlight the `if n < 0:` block and the `for i in range(2, n + 1):` loop.

### Scene 3
**Narration:** "Finally we run the demo and verify the behavior with unit tests." 
**Visual:** Terminal output showing `factorial(5) = 120` and a green test run.
**Code moment:** Highlight the `if __name__ == '__main__':` block and the `unittest.main()` call.
