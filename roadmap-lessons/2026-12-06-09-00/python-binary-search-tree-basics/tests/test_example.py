import unittest
from src.example import BinarySearchTree

class TestBinarySearchTree(unittest.TestCase):
    def setUp(self) -> None:
        self.bst = BinarySearchTree()
        for v in [10, 5, 15, 3, 7]:
            self.bst.insert(v)

    def test_inorder(self):
        self.assertEqual(self.bst.inorder(), [3, 5, 7, 10, 15])

    def test_search_existing(self):
        for v in [3, 5, 7, 10, 15]:
            self.assertTrue(self.bst.search(v))

    def test_search_missing(self):
        for v in [0, 8, 20]:
            self.assertFalse(self.bst.search(v))

    def test_insert_duplicate(self):
        # Insert a duplicate and ensure the tree shape doesn't change
        self.bst.insert(10)
        self.assertEqual(self.bst.inorder(), [3, 5, 7, 10, 15])

if __name__ == "__main__":
    unittest.main()
