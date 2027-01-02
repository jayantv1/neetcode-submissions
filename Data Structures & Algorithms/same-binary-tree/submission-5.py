# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            print("1")
            return True
        elif not p or not q:
            print("2")
            return False
        elif p.val != q.val:
            print(p.left, q.left)
            return False


        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)