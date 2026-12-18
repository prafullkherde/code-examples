import unittest
from src.example import Matrix

class TestMatrixMultiplication(unittest.TestCase):
    def test_multiplication(self):
        A = Matrix([[1, 2], [3, 4]])
        B = Matrix([[5, 6], [7, 8]])
        C = A @ B
        self.assertEqual(C.rows, [[19, 22], [43, 50]])

    def test_invalid_dimensions(self):
        A = Matrix([[1, 2, 3], [4, 5, 6]])  # 2x3
        B = Matrix([[7, 8], [9, 10]])       # 2x2
        with self.assertRaises(ValueError):
            _ = A @ B

    def test_repr(self):
        M = Matrix([[1, 0], [0, 1]])
        self.assertEqual(repr(M), "Matrix([[1, 0], [0, 1]])")

if __name__ == "__main__":
    unittest.main()
