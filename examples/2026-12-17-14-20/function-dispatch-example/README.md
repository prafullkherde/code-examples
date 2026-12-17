# Function Dispatch Example

## Learning aim
Teach how to define and use a **function that dispatches behavior based on an argument**. The example shows a single Python function that receives two numbers and a string indicating the operation (`"add"`, `"sub"`, `"mul"`, `"div"`). It returns the computed result or raises an error for an unknown operation. This demonstrates the foundational concept of **functions**, **parameter handling**, and **simple control flow**.

## Fundamentals
- **Function definition** – `def name(params):` creates a reusable block of code.
- **Parameters** – values passed to the function; here we use positional parameters `a`, `b` and a keyword‑style selector `op`.
- **Return value** – the result is sent back to the caller with `return`.
- **Error handling** – `raise ValueError` signals an invalid operation; callers can catch this.
- **Control flow** – an `if/elif/else` chain selects the correct arithmetic operation.

## How the code works
The module `src/example.py` contains a single public function `apply_operation(a, b, op)`. It:
1. Checks `op` against the supported operation strings.
2. Performs the corresponding arithmetic on `a` and `b`.
3. Returns the numeric result.
4. If `op` is not recognised, it raises `ValueError` with a clear message.
5. Division by zero is naturally propagated as a `ZeroDivisionError`, which the test suite verifies as an edge case.

## Folder structure
```
project_root/
├─ src/
│  └─ example.py
├─ tests/
│  ├─ __init__.py
│  └─ test_example.py
└─ README.md
```

## Requirements
- Python 3.11 or newer (standard library only).
- No external dependencies, no API keys, no network access.

## Run the example
```bash
python -c "from src.example import apply_operation; print(apply_operation(5, 3, 'add'))"
```
Expected output:
```
8
```

## Run the tests
```bash
python -m unittest discover -s tests
```
All tests should pass.

## Expected result
- Correct arithmetic results for the four supported operations.
- `ValueError` for an unknown operation string.
- Propagation of `ZeroDivisionError` when dividing by zero.

## Try changing it
- Add more operations (e.g., modulus, exponentiation).
- Accept the operation as a callable instead of a string.
- Extend the function to work with sequences of numbers.

---
**Upstream reference** (for context only, not used directly):
- Repository: https://github.com/aterai/java-swing-tips
- Selected example (Java function‑key handling): https://github.com/aterai/java-swing-tips/tree/main/examples/FunctionKeyStartEditing/src/java/example

The teaching implementation isolates the *function* concept in Python, making it approachable for beginners while staying completely independent of the original Java Swing code.

## Phase 1 source references
- Repository: [aterai/java-swing-tips](https://github.com/aterai/java-swing-tips)
- Selected source folder: [`examples/FunctionKeyStartEditing/src/java/example`](https://github.com/aterai/java-swing-tips/tree/main/examples/FunctionKeyStartEditing/src/java/example)

This lesson is original teaching code informed by the linked discovery; it is not a copy of the upstream implementation. Check the upstream repository's license before reusing its materials.
