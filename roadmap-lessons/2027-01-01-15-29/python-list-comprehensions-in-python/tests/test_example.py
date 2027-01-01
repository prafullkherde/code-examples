import unittest
from src.example import square_even_numbers

class TestSquareEvenNumbers(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(square_even_numbers([1, 2, 3, 4, 5, 6]), [4, 16, 36])

    def test_empty(self):
        self.assertEqual(square_even_numbers([]), [])

    def test_negative_and_zero(self):
        self.assertEqual(square_even_numbers([-3, -2, 0, 1]), [4, 0])

if __name__ == "__main__":
    unittest.main()
