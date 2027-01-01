import unittest
from src.example import train_and_evaluate

class TestTrainAndEvaluate(unittest.TestCase):
    def test_basic(self):
        X = [[1.0, 2.0], [2.0, 1.0], [3.0, 4.0], [4.0, 3.0]]
        y = [10.0, 12.0, 20.0, 22.0]
        res = train_and_evaluate(X, y)
        # training split will be first 2 rows, test the last 2
        # mean target on train = (10+12)/2 = 11
        # test targets = [20,22] => MAE = (|20-11|+|22-11|)/2 = (9+11)/2 = 10
        self.assertAlmostEqual(res["mean_target"], 11.0)
        self.assertAlmostEqual(res["mae"], 10.0)

    def test_invalid_shapes(self):
        X = [[1.0, 2.0], [3.0, 4.0]]
        y = [1.0]
        with self.assertRaises(ValueError):
            train_and_evaluate(X, y)

if __name__ == "__main__":
    unittest.main()
