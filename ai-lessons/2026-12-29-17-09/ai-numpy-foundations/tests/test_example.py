import unittest
from src.example import batch_transform

class TestBatchTransform(unittest.TestCase):
    def test_basic_repeat(self):
        data = [[1, 2], [3, 4]]
        result = batch_transform(data, 2)
        expected = [[1, 2], [1, 2], [3, 4], [3, 4]]
        self.assertEqual(result, expected)
        self.assertEqual(len(result), 4)
        self.assertEqual(len(result[0]), 2)

    def test_invalid_batch_factor(self):
        with self.assertRaises(ValueError):
            batch_transform([[1, 2]], 0)
        with self.assertRaises(ValueError):
            batch_transform([[1, 2]], -1)
        with self.assertRaises(ValueError):
            batch_transform([[1, 2]], 'a')

    def test_invalid_matrix(self):
        with self.assertRaises(ValueError):
            batch_transform([], 1)
        with self.assertRaises(ValueError):
            batch_transform([[]], 1)
        with self.assertRaises(ValueError):
            batch_transform([[1, 2], [3]], 1)
        with self.assertRaises(TypeError):
            batch_transform([[1, 'x']], 1)

if __name__ == '__main__':
    unittest.main()
