## Problem to solve
Create a tiny utility that demonstrates NumPy‑style shape handling and broadcasting without using NumPy. The function should take a 2‑D numeric fixture (list of lists) and a batch factor, then repeat each row batch_factor times, yielding a new “batched” shape.

## Mental model
Think of the input as a matrix with shape (samples, features). Broadcasting in NumPy would let us expand a 1‑D vector across rows. Here we explicitly repeat rows, mimicking a batch dimension.

## Code map
- `src/example.py` – public `batch_transform(data, batch_factor)`
- `if __name__ == '__main__'` – tiny demo printing shapes before/after
- `tests/test_example.py` – unittest suite covering valid and invalid cases

## Run
```bash
python -m src.example
python -m unittest discover -s tests
```

## Validation
The test suite checks that:
- The output length equals `len(data) * batch_factor`
- Each original row appears exactly `batch_factor` times in order
- Type and value errors are raised for bad inputs

## Trade-offs
- Pure‑Python loops are slower than NumPy vectorisation but keep the lesson self‑contained.
- Using lists limits numeric precision checks; we rely on Python's built‑in float.

## Limitations
- Only 2‑D numeric data is supported.
- No actual broadcasting of differing dimensions – we only repeat rows.

## Video storyboard
### Scene 1
**Narration**: "We start with a simple matrix of samples and features."
**Visual**: Show a table with two rows and three columns.
**Code moment**: `data = [[1,2,3],[4,5,6]]`

### Scene 2
**Narration**: "Applying a batch factor repeats each row, creating a larger batch dimension."
**Visual**: The original rows expand vertically.
**Code moment**: `batch_transform(data, 3)` produces six rows.

### Scene 3
**Narration**: "The function validates inputs and returns the new shape, ready for model consumption."
**Visual**: Printout of new shape `(6, 3)`.
**Code moment**: `print('New shape:', len(result), 'x', len(result[0]))`
