import unittest
from src.example import Calculator


class TestCalculator(unittest.TestCase):
    """Tests that demonstrate fixture‑style isolation using setUp/tearDown.

    A new Calculator instance is created for every test method, mirroring the
    behaviour of a pytest fixture with function scope.
    """

    def setUp(self) -> None:
        # Fixture: a fresh Calculator for each test
        self.calc = Calculator()

    def tearDown(self) -> None:
        # Explicit cleanup (not strictly required here, but illustrative)
        del self.calc

    def test_addition(self) -> None:
        result = self.calc.add(2, 3)
        self.assertEqual(result, 5)

    def test_subtraction(self) -> None:
        result = self.calc.subtract(10, 4)
        self.assertEqual(result, 6)


if __name__ == "__main__":
    unittest.main()
