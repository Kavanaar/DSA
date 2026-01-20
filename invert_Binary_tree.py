class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def invert_tree(root):
    if root is None:
        return None
    
    queue = [root]   # initialize queue with root
    print(root.val)

    while queue:
        node = queue.pop(0)  # dequeue front element
        print(node.val)

        # swap children
        node.left, node.right = node.right, node.left

        # enqueue children if not None
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return root


# Helper to print tree level-order
def print_level_order(root):
    if not root:
        return []
    
    result, queue = [], [root]
    while queue:
        node = queue.pop(0)
        result.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


# Build tree
root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)
root.right.left = TreeNode(6)
root.right.right = TreeNode(9)

print(print_level_order(root))
res = invert_tree(root)
print(print_level_order(res))
