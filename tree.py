class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert(node.left, value)
        if value > node.value:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert(node.right, value)

    def find(self, value):
        return self._find(self.root, value)

    def _find(self, node, value):
        if node is None:
            return False
        if node.value == value:
            return True
        elif value < node.value:
            return self._find(node.left, value)
        else:
            return self._find(node.right, value)

    def print_inorder(self):
        if self.root is None:
            print("Tree is empty")
            return
        print(self.root.value)
        self._print_inorder(self.root, "")

    def _print_inorder(self, node, prefix):
        children = []
        if node.left:
            children.append(("L", node.left))

        if node.right:
            children.append(("R", node.right))

        for i, (side, child) in enumerate(children):
            is_last = i == len(children) - 1
            connector = "|___" if is_last else "|---"
            print(prefix + connector + f"{side}: {child.value}")
            extension = "        " if is_last else "|       "
            self._print_inorder(child, prefix + extension)