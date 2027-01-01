import unittest
from src.example import train_step

class TestTrainStep(unittest.TestCase):
    def test_basic(self):
        data = [1.0, 2.0]
        target = [0.0, 2.0]
        weight = [1.0, 1.0]
        loss, new_w = train_step(data, target, weight, lr=0.1)
        # loss = ((1-0)^2*1) + ((2-2)^2*1) = 1
        self.assertAlmostEqual(loss, 1.0)
        # grads = [1, 0] => new_w = [1-0.1*1, 1-0.1*0] = [0.9, 1.0]
        self.assertEqual(new_w, [0.9, 1.0])

    def test_invalid_lengths(self):
        with self.assertRaises(ValueError):
            train_step([1], [2, 3], [0.5], lr=0.1)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            train_step('not a list', [1], [1], lr=0.1)

    def test_negative_lr(self):
        with self.assertRaises(ValueError):
            train_step([1], [1], [1], lr=-0.01)

if __name__ == '__main__':
    unittest.main()
