class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

hash = {}
def bt(pre, ino):
    for i in range(0,len(ino)-1):
        hash[ino[i]] = i
    print(f'hashmap {hash}')
    
    pre_index = 0              # pre order root

    def helper(left_sub, right_sub):
        if left_sub > right_sub:
            return None
        node = pre[0]
        TreeNode(node)
        
    return helper(0, len(inorder) - 1)
        


preorder = [3,9,20,15,7]
inorder = [9,3,15,20,7]
bt(preorder, inorder)