"""Base node class and decision tree."""

class Node:
    def __init__(self, is_leaf: bool):
        self.is_leaf = is_leaf
        self.value = None
        self.left = None
        self.right = None


class DecisionTree:
    def __init__(self):
        self.max_depth = 2
        self.root = Node(is_leaf=False)

    def _calculate_gain(self):

    def _build_tree():
        pass
        
