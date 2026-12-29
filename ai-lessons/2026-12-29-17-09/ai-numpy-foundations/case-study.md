Problem
We need a lightweight demonstration of how shape manipulation works for AI data pipelines without pulling in heavy libraries.

Context
In many tutorials NumPy is used to reshape tensors and broadcast vectors. For a pure‑Python lesson we simulate a batch dimension by repeating rows of a numeric matrix.

Decision
Implement `batch_transform` that validates a 2‑D list, ensures uniform row length, and repeats each row a given number of times. This mirrors NumPy's `np.repeat` along axis 0.

Implementation
See `src/example.py`. The function performs input checks, copies rows, and builds the new list. A `__main__` block prints original and new shapes for a fixture.

Validation
Unit tests in `tests/test_example.py` cover correct repetition, shape checks, and all error paths. Running the demo shows:
```
Original shape: 2 x 3
Transformed shape: 6 x 3
[1.0, 2.0, 3.0]
[1.0, 2.0, 3.0]
[1.0, 2.0, 3.0]
[4.0, 5.0, 6.0]
[4.0, 5.0, 6.0]
[4.0, 5.0, 6.0]
```

Trade-offs
- Pure Python is slower than NumPy vectorised ops.
- Limited to numeric 2‑D data; no higher‑dimensional broadcasting.

Limitations
- No support for sparse data or mixed types.
- Large batch factors may consume memory quickly because rows are duplicated explicitly.
