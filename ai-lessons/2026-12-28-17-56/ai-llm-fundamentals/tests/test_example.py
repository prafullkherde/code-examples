import unittest
from src.example import estimate

class TestEstimate(unittest.TestCase):
    def test_valid_estimations(self):
        result = estimate(100, "tiny-model")
        self.assertAlmostEqual(result["cost"], 0.001)  # 100 * 0.00001
        self.assertAlmostEqual(result["latency"], 0.25)  # 0.05 + 100/500

        result = estimate(0, "large-model")
        self.assertEqual(result["cost"], 0.0)
        self.assertAlmostEqual(result["latency"], 0.2)  # base latency only

    def test_invalid_tokens(self):
        with self.assertRaises(ValueError):
            estimate(-5, "tiny-model")
        with self.assertRaises(ValueError):
            estimate("ten", "tiny-model")

    def test_unknown_model(self):
        with self.assertRaises(ValueError):
            estimate(10, "unknown-model")

if __name__ == "__main__":
    unittest.main()
