import unittest
from src.example import VectorStore, search_knn, euclidean_distance

class TestVectorStore(unittest.TestCase):
    def setUp(self):
        self.store = VectorStore([
            ("a", [0.0, 0.0]),
            ("b", [1.0, 0.0]),
            ("c", [0.0, 1.0]),
            ("d", [1.0, 1.0]),
        ])

    def test_euclidean_distance(self):
        self.assertAlmostEqual(euclidean_distance([0, 0], [3, 4]), 5.0)
        with self.assertRaises(ValueError):
            euclidean_distance([0, 0], [1])

    def test_search_knn_basic(self):
        # Query at origin should return nearest vectors in order a, b/c (distance 0,1,1)
        results = search_knn([0, 0], 2, self.store)
        self.assertEqual(len(results), 2)
        ids = [r[0] for r in results]
        self.assertEqual(ids, ["a", "b"])  # "b" comes before "c" alphabetically after sorting by distance

    def test_k_larger_than_store(self):
        results = search_knn([0, 0], 10, self.store)
        self.assertEqual(len(results), 4)  # all items returned

    def test_invalid_k(self):
        with self.assertRaises(ValueError):
            search_knn([0, 0], 0, self.store)

    def test_nonexistent_dimension(self):
        # Store vectors are 2‑dimensional; query with 3‑dimensional vector should raise
        with self.assertRaises(ValueError):
            search_knn([0, 0, 0], 1, self.store)

if __name__ == "__main__":
    unittest.main()
