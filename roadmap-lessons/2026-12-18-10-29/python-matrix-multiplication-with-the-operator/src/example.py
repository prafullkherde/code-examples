class Matrix:
    """A minimal matrix class that supports the ``@`` operator.

    The matrix is stored as a list of rows (list of lists). All rows must have the
    same length; otherwise a ``ValueError`` is raised.
    """

    def __init__(self, rows):
        if not rows or not isinstance(rows, list):
            raise ValueError("Matrix must be a non‑empty list of rows")
        row_len = len(rows[0])
        for r in rows:
            if not isinstance(r, list) or len(r) != row_len:
                raise ValueError("All rows must be lists of equal length")
        self.rows = rows
        self.n_rows = len(rows)
        self.n_cols = row_len

    def __matmul__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.n_cols != other.n_rows:
            raise ValueError(
                f"Incompatible dimensions: {self.n_rows}x{self.n_cols} cannot be multiplied with {other.n_rows}x{other.n_cols}"
            )
        # Compute result matrix using list comprehensions
        result = []
        for i in range(self.n_rows):
            result_row = []
            for j in range(other.n_cols):
                # dot product of row i of self with column j of other
                cell = sum(self.rows[i][k] * other.rows[k][j] for k in range(self.n_cols))
                result_row.append(cell)
            result.append(result_row)
        return Matrix(result)

    def __repr__(self):
        return f"Matrix({self.rows})"


if __name__ == "__main__":
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])
    C = A @ B
    print(C)
