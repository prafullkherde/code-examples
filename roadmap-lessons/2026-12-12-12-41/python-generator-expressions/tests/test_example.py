import unittest
from src.example import sum_of_squares, long_words, first_three_from_generator

class TestGeneratorExpressions(unittest.TestCase):
    def test_sum_of_squares(self):
        self.assertEqual(sum_of_squares(10), 285)
        self.assertEqual(sum_of_squares(0), 0)

    def test_long_words_filter(self):
        words = ["a", "ab", "abc", "abcd", "abcde"]
        self.assertEqual(long_words(words), ["abcd", "abcde"])

    def test_first_three(self):
        gen = (i * 2 for i in range(10))
        self.assertEqual(first_three_from_generator(gen), (0, 2, 4))

if __name__ == "__main__":
    unittest.main()
