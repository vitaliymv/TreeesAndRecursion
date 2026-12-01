from tree import BST
from random import randint

my_tree = BST()
data = [randint(1, 100) for _ in range(100)]
for value in data:
    my_tree.insert(value)

# my_tree.print_inorder()

