import typing

def _validate_matrix(matrix: typing.List[typing.List[float]]) -> None:
    if not isinstance(matrix, list) or not matrix:
        raise ValueError('data must be a non‑empty list of rows')
    row_len = None
    for row in matrix:
        if not isinstance(row, list) or not row:
            raise ValueError('each row must be a non‑empty list')
        if row_len is None:
            row_len = len(row)
        elif len(row) != row_len:
            raise ValueError('all rows must have the same length')
        for item in row:
            if not isinstance(item, (int, float)):
                raise TypeError('matrix elements must be int or float')

def batch_transform(data: typing.List[typing.List[float]], batch_factor: int) -> typing.List[typing.List[float]]:
    """Return a new list where each row of *data* is repeated *batch_factor* times.

    Args:
        data: 2‑D list of numeric values (shape ``(samples, features)``).
        batch_factor: positive integer indicating how many times to repeat each row.

    Returns:
        A new 2‑D list with shape ``(samples * batch_factor, features)``.
    """
    if not isinstance(batch_factor, int) or batch_factor <= 0:
        raise ValueError('batch_factor must be a positive integer')
    _validate_matrix(data)
    result: typing.List[typing.List[float]] = []
    for row in data:
        result.extend([row.copy() for _ in range(batch_factor)])
    return result

if __name__ == '__main__':
    fixture = [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]
    print('Original shape:', len(fixture), 'x', len(fixture[0]))
    transformed = batch_transform(fixture, 3)
    print('Transformed shape:', len(transformed), 'x', len(transformed[0]))
    for r in transformed:
        print(r)
