import unittest
from src.example import greet

class TestExample(unittest.TestCase):
    def test_greet_alice(self):
        result = greet("Alice")
        self.assertIn("Hello, Alice!", result)
        self.assertIn("Alice is a developer.", result)
        self.assertTrue(result.endswith("Numbers: 0 1 2 3 4 "))

    def test_greet_other(self):
        result = greet("Bob")
        self.assertIn("Hello, Bob!", result)
        self.assertIn("Nice to meet you.", result)
        self.assertTrue(result.endswith("Numbers: 0 1 2 3 4 "))

if __name__ == "__main__":
    unittest.main()
