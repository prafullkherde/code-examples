import unittest
from src.example import apply_operation

class TestApplyOperation(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(apply_operation(2, 3, "add"), 5)

    def test_subtraction(self):
        self.assertEqual(apply_operation(5, 2, "sub"), 3)

    def test_multiplication(self):
        self.assertEqual(apply_operation(4, 2.5, "mul"), 10.0)

    def test_division(self):
        self.assertAlmostEqual(apply_operation(9, 3, "div"), 3.0)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            apply_operation(1, 0, "div")

    def test_unsupported_operation(self):
        with self.assertRaises(ValueError) as cm:
            apply_operation(1, 2, "mod")
        self.assertIn("Unsupported operation", str(cm.exception))

if __name__ == "__main__":
    unittest.main()
