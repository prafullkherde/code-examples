# Methods and Dunder Methods

## Learning aim
Teach beginners how to define regular methods and special "dunder" methods inside a class, and how those methods affect object behavior such as initialization, string representation, and addition.

## Fundamentals
- **Method**: a function defined inside a class; the first parameter is usually `self`.
- **Dunder method**: a method whose name starts and ends with double underscores, e.g. `__init__`, `__str__`, `__add__`. Python calls these automatically in specific situations.
- Common dunder methods covered:
  - `__init__(self, ...)` – called when a new instance is created.
  - `__str__(self)` – defines the human‑readable string returned by `str(obj)` or `print(obj)`.
  - `__repr__(self)` – developer‑oriented representation, used in the REPL.
  - `__add__(self, other)` – defines the behavior of the `+` operator.
  - `area(self)` – an example of a regular method.

## How the code works
The example defines a `Rectangle` class that stores `width` and `height`.
- `__init__` stores those values.
- `area` returns the rectangle’s area (regular method).
- `__str__` returns a friendly description.
- `__repr__` returns a reproducible string.
- `__add__` allows two rectangles to be added, producing a new rectangle whose width and height are the sums of the operands.
The script creates two rectangles, prints them, adds them, and prints the result.

## Requirements
- Python 3.12 (standard library only)

## Run the example
```bash
python src/example.py
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Expected result
Running the script prints something like:
```
Rectangle(width=3, height=4)
Rectangle(width=5, height=2)
Rectangle(width=8, height=6)
```
All unit tests should pass with an output similar to:
```
test_addition (__main__.TestRectangle) ... ok
test_area (__main__.TestRectangle) ... ok
test_str (__main__.TestRectangle) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.001s

OK
```

## Try changing it
- Modify `__add__` to multiply dimensions instead of adding them.
- Add a `__eq__` method to compare two rectangles for equality.
- Implement a `scale(self, factor)` regular method that returns a new scaled rectangle.

---

**File list**
- `src/example.py`
- `tests/__init__.py`
- `tests/test_example.py`

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/methods@zAS4YiEJ6VPsyABrkIG8i.md)
