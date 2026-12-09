import unittest
from src.example import square_numbers

class TestSquareNumbers(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(square_numbers([1, 2, 3]), [1, 4, 9])

    def test_empty(self):
        self.assertEqual(square_numbers([]), [])

    def test_negative(self):
        self.assertEqual(square_numbers([-1, -2]), [1, 4])

    def test_type_error_input_not_list(self):
        with self.assertRaises(TypeError):
            square_numbers("not a list")

    def test_type_error_element_not_int(self):
        with self.assertRaises(TypeError):
            square_numbers([1, 2, 3.5])

if __name__ == "__main__":
    unittest.main()
