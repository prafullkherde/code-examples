import unittest
from src.example import summarize_deployment

class TestSummarizeDeployment(unittest.TestCase):
    def test_valid_input(self):
        result = summarize_deployment(2, "python:3.12")
        self.assertEqual(result, {"replicas": 2, "image": "python:3.12"})

    def test_negative_replicas(self):
        with self.assertRaises(ValueError):
            summarize_deployment(-1, "busybox")

    def test_non_int_replicas(self):
        with self.assertRaises(ValueError):
            summarize_deployment(1.5, "busybox")

    def test_empty_image(self):
        with self.assertRaises(ValueError):
            summarize_deployment(1, "")

    def test_non_str_image(self):
        with self.assertRaises(ValueError):
            summarize_deployment(1, 123)

if __name__ == "__main__":
    unittest.main()
