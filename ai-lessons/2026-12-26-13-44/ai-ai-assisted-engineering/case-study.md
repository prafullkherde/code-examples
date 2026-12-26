## Problem
Compute the factorial of a non‑negative integer in a reusable, well‑tested way.

## Context
An AI‑assistant suggested a recursive solution, but the team wanted an iterative approach to avoid recursion limits and to keep the code easy to understand for beginners.

## Decision
Adopt an iterative loop, add explicit input validation, and expose a single public function. Include a demonstration block and a comprehensive unittest suite.

## Implementation
The final code lives in ``src/example.py`` with the function ``factorial``. The ``__main__`` guard runs a demo (`factorial(5)`). Tests reside in ``tests/test_example.py`` and cover base cases, typical values, a larger value, and error handling.

## Validation
Running ``python -m unittest discover -s tests`` yields all green tests. The demo prints ``factorial(5) = 120`` confirming correct behavior.

## Trade-offs
- Iterative loop ensures constant stack usage.
- Input validation improves robustness at negligible cost.
- Simplicity outweighs the elegance of a recursive version for this audience.

## Limitations
- Does not handle non‑integer or negative inputs beyond raising ``ValueError``.
- Extremely large ``n`` may consume memory/time, but Python's big integers handle size gracefully.
