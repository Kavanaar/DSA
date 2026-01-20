class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

'''def isMirror(t1, t2):
    if t1 is None and t2 is None:
        return True
    if t1 is None or t2 is None:
        return False 
    
    return (t1.val == t2.val) and isMirror(t1.left, t2.right) and isMirror(t1.right, t2.left)'''

def isMirror(t1, t2):
    queue = [(t1, t2)]

    while queue:
        t1, t2 = queue.pop(0)
        if t1 is None and t2 is None:
            continue
        if t1 is None or t2 is None:
            return False 
        if t1.val != t2.val:
            return False
        queue.append((t1.left, t2.right))
        queue.append((t1.right, t2.left))
    return True

root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(2)
root.left.left = TreeNode(3)
root.left.right = TreeNode(4)
root.right.left = TreeNode(4)
root.right.right = TreeNode(3)
bool = isMirror(root.left, root.right)
print(bool)