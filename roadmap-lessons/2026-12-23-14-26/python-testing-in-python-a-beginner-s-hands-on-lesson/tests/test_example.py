import unittest
from src.example import is_palindrome


class TestIsPalindrome(unittest.TestCase):
    def test_even_palindrome(self):
        self.assertTrue(is_palindrome("noon"))

    def test_odd_palindrome(self):
        self.assertTrue(is_palindrome("civic"))

    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("python"))


if __name__ == "__main__":
    unittest.main()
