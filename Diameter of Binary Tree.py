class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def diameterOfBinaryTree(root):
    diameter = 0

    def height(root):
        nonlocal diameter
        if root is None:
            return 0
        left_height = height(root.left)
        right_height = height(root.right)
        diameter = max(diameter, left_height + right_height)
        return 1 + max(left_height, right_height)
    
    height(root)
    return diameter


root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

h = diameterOfBinaryTree(root)
print(h)