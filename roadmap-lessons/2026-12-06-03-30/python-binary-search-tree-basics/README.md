# Binary Search Tree Basics

## Learning aim
Learn how a binary search tree (BST) works, how to insert values, search for a key, and retrieve the values in sorted order.

## Fundamentals
A BST is a binary tree where for every node:
- All keys in the left subtree are **less** than the node’s key.
- All keys in the right subtree are **greater** than the node’s key.
This ordering makes lookup, insertion, and deletion efficient (average O(log n)).

## How the code works
`src/example.py` defines a small `Node` class and a `BinarySearchTree` wrapper:
- `insert(key)`: walks the tree and adds a new node at the correct leaf position.
- `search(key)`: returns `True` if the key exists, otherwise `False`.
- `inorder()`: returns a list of keys in ascending order by performing an inorder traversal.
The script at the bottom demonstrates inserting a few numbers and printing the sorted list.

## Requirements
- Python 3.12 (standard library only)

## Run the example
```bash
python src/example.py
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Expected result
Running the example prints the sorted list of inserted numbers:
```
Inorder traversal: [3, 5, 7, 10, 15]
```
All unit tests should pass.

## Try changing it
- Insert duplicate values and observe that the tree ignores them.
- Change the inserted numbers and see a different sorted output.
- Implement a `delete` method as an extra challenge.

---

# Files
- `src/example.py` – BST implementation and demo.
- `tests/test_example.py` – Unit tests for insertion and searching.
- `tests/__init__.py` – Makes `tests` a package.

## Live source references
- Developer-roadmap topic: [selected topic](https://raw.githubusercontent.com/nilbuild/developer-roadmap/master/roadmaps/python/content/binary-search-tree@uJIqgsqUbE62Tyo3K75Qx.md)
- Related project catalog reference: [selected project](https://github.com/langchain-ai/rag-from-scratch)
