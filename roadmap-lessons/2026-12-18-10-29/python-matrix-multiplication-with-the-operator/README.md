# Matrix Multiplication with the `@` Operator

## Problem to solve
Developers often need to multiply matrices, but using loops and the `*` operator can be confusing because `*` performs element‑wise multiplication for NumPy arrays. Before Python 3.5 the syntax was noisy, and newcomers may not know that the `@` operator exists for true matrix multiplication.

## Learning aim
Learn how to implement a tiny, pure‑Python matrix class that overloads the ``@`` operator so that two 2‑D lists can be multiplied with readable syntax:

```python
C = A @ B
```

## Fundamentals
* The ``@`` operator is defined by the special method ``__matmul__``.
* Matrix multiplication requires the number of columns in the left operand to equal the number of rows in the right operand.
* The result matrix has dimensions *rows of left* × *columns of right*.

## Mental model
```
[[a,b],      [[e,f],      [[a*e+b*g, a*f+b*h],
  [c,d]]  @   [g,h]]  =   [c*e+d*g, c*f+d*h]]
```
*input* → *pairwise dot‑product of rows and columns* → *result matrix*

## How the code works
1. **`Matrix` class** stores a 2‑D list and validates that it is rectangular.
2. ``__matmul__`` checks dimension compatibility, then builds the result using list comprehensions that compute the dot product of each row of ``self`` with each column of ``other``.
3. ``__repr__`` returns a readable representation for debugging.
4. ``example.py`` demonstrates the operator with two 2 × 2 matrices.

## Code map
* Implementation: `src/example.py` – defines the ``Matrix`` class and a tiny demo.
* Tests: `tests/test_example.py` – unit tests for correct multiplication, dimension errors, and the ``repr`` output.

## Evidence and sources
* Roadmap topic: "@ (Matrix Multiplication Operator)" – explains that ``@`` is the dedicated matrix‑multiply operator introduced by PEP 465.
* Python documentation for ``object.__matmul__`` – confirms the method name and expected behaviour.

## Video storyboard
### Scene 1
**Narration:** "We start with two ordinary Python lists representing matrices."
**Visual:** Show two 2‑D lists side by side, highlighted rows and columns.
**Code moment:**
```python
A = Matrix([[1, 2], [3, 4]])
B = Matrix([[5, 6], [7, 8]])
```
### Scene 2
**Narration:** "The ``@`` operator calls ``__matmul__`` which checks dimensions and computes each cell as a dot product."
**Visual:** Diagram of row‑column multiplication with arrows.
**Code moment:**
```python
C = A @ B
```
### Scene 3
**Narration:** "The result is printed, showing a clean, readable matrix multiplication syntax."
**Visual:** Terminal output with the resulting matrix.
**Code moment:**
```python
print(C)  # -> Matrix([[19, 22], [43, 50]])
```

## Requirements
* Python 3.12 (standard library only)
* No external packages

## Run the example
```bash
python src/example.py
```
Expected output:
```
Matrix([[19, 22], [43, 50]])
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```
Expected output (truncated):
```
test_invalid_dimensions ... ok
test_multiplication ... ok
test_repr ... ok
```

## Expected result
The demo prints the product of the two matrices, and the test suite confirms correct behaviour and error handling.

## Try changing it
* Modify the matrices to 3 × 3 and observe the result.
* Introduce a mismatched size (e.g., 2 × 3 multiplied by 2 × 2) and see the raised ``ValueError``.
* Implement ``__rmatmul__`` to support ``list @ Matrix`` if desired.

---

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/@tbR_h9NpZ5tBTYuCfwkcY.md)
