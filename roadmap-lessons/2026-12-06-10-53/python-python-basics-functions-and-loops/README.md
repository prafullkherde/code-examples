# Python Basics: Functions and Loops

## Learning aim
Teach beginners how to define functions, use loops, and work with basic data types in Python.

## Fundamentals
- **Functions**: reusable blocks of code defined with `def`.
- **Loops**: `for` loops to iterate over sequences.
- **Lists**: ordered collections that can be iterated.
- **Printing**: `print()` for output.

## How the code works
The example program (`src/example.py`) defines a function `square_numbers` that receives a list of integers, squares each number using a `for` loop, and returns a new list. The `main` block demonstrates the function with a sample list and prints the result.

## Requirements
- Python 3.12 (or any recent Python 3 version)
- No external libraries needed; uses only the standard library.

## Run the example
```bash
python src/example.py
```
Expected output:
```
Original list: [1, 2, 3, 4, 5]
Squared list: [1, 4, 9, 16, 25]
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Expected result
All tests should pass, confirming that `square_numbers` correctly processes various inputs, including empty lists and negative numbers.

## Try changing it
- Modify the list in `src/example.py` to include larger numbers.
- Change the function to compute cubes instead of squares.
- Add a new test that checks behavior with non‑integer inputs (should raise `TypeError`).

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/learn-the-basics@GISOFMKvnBys0O0IMpz2J.md)
