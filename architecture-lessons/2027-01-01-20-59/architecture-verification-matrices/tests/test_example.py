# tests/test_example.py
import unittest
from src.example import evaluate_matrix

class TestMatrixEvaluator(unittest.TestCase):
    def test_basic(self):
        matrix = [
            {"requirement": "A", "status": "pass"},
            {"requirement": "B", "status": "fail"},
        ]
        required = ["A", "B", "C"]
        result = evaluate_matrix(matrix, required)
        self.assertEqual(result["uncovered"], ["C"])
        self.assertEqual(result["failed"], ["B"])

    def test_all_pass(self):
        matrix = [
            {"requirement": "X", "status": "pass"},
            {"requirement": "Y", "status": "pass"},
        ]
        required = ["X", "Y"]
        result = evaluate_matrix(matrix, required)
        self.assertEqual(result["uncovered"], [])
        self.assertEqual(result["failed"], [])

if __name__ == "__main__":
    unittest.main()
