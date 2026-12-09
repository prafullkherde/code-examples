import unittest
from src.example import run_threads

class TestThreadingExample(unittest.TestCase):
    def test_thread_count(self):
        """run_threads should return exactly the number of IDs requested."""
        result = run_threads(5)
        self.assertEqual(len(result), 5)
        # Ensure each expected ID appears once
        self.assertCountEqual(result, list(range(5)))

    def test_default_behavior(self):
        """Default call creates three threads."""
        result = run_threads()
        self.assertEqual(len(result), 3)
        self.assertCountEqual(result, [0, 1, 2])

if __name__ == "__main__":
    unittest.main()
