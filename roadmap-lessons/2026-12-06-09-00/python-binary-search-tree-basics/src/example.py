class Node:
    """A node in the binary search tree."""

    def __init__(self, key: int):
        self.key = key
        self.left: "Node | None" = None
        self.right: "Node | None" = None


class BinarySearchTree:
    """A minimal binary search tree supporting insert, search, and inorder traversal."""

    def __init__(self):
        self.root: Node | None = None

    def insert(self, key: int) -> None:
        """Insert *key* into the tree. Duplicate keys are ignored."""
        if self.root is None:
            self.root = Node(key)
            return
        current = self.root
        while True:
            if key == current.key:
                # Duplicate – do nothing
                return
            elif key < current.key:
                if current.left is None:
                    current.left = Node(key)
                    return
                current = current.left
            else:  # key > current.key
                if current.right is None:
                    current.right = Node(key)
                    return
                current = current.right

    def search(self, key: int) -> bool:
        """Return ``True`` if *key* exists in the tree, else ``False``."""
        current = self.root
        while current is not None:
            if key == current.key:
                return True
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        return False

    def _inorder(self, node: Node | None, result: list[int]) -> None:
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.key)
        self._inorder(node.right, result)

    def inorder(self) -> list[int]:
        """Return a list of all keys in ascending order."""
        result: list[int] = []
        self._inorder(self.root, result)
        return result


if __name__ == "__main__":
    bst = BinarySearchTree()
    for value in [10, 5, 15, 3, 7]:
        bst.insert(value)
    print("Inorder traversal:", bst.inorder())
