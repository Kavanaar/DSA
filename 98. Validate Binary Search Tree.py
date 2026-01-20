from math import inf

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

#BFS approach
def isValidBST(root):
    if not root:
        return True

    queue = [(root, -inf, inf)]

    while queue:
        node, low, high = queue.pop(0)

        # not enough to just compare a node with its immediate left or right child. You must make sure all descendants follow the rule.
        #so its in correct
        """if node.left and node.left.val > node.val:
            return False
        if node.right and node.right.val < node.val:
            return False"""
        
        if not (low < node.val < high):
            return False
        
        if node.left:
            queue.append((node.left, low, node.val))
        if node.right:
            queue.append((node.right, node.val, high))

    return True


#DFS approach
def isValid(root):
    def helper(node, low, high):
        if not node:
            return True
    
        if not (low < node.val < high):
            return False
        
        left_ok = helper(node.left, low, node.val)
        right_ok = helper(node.right, node.val, high)
        
        return left_ok and right_ok

    return helper(root, -inf, inf)




root = TreeNode(5)
root.left = TreeNode(1)
root.right = TreeNode(7)
bool = isValid(root)
print(bool)