class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

pre = []
def preorder(root):
    if root is None:
        return None
    pre.append(root.val)
    preorder(root.left)
    preorder(root.right)

array = []
def inorders(root):
    if root is None:
        return None
    inorders(root.left)
    array.append(root.val)
    inorders(root.right)


post = []
def postorder(root):
    if root is None:
        return None
    postorder(root.left)
    postorder(root.right)
    post.append(root.val)    

root = TreeNode(5)
root.left = TreeNode(2)
root.right = TreeNode(7)   
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)   
preorder(root)
print(f'preorder {pre}')
inorders(root)
print(f'inorder {array}')
postorder(root)
print(f'postorder {post}')