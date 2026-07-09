# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: Optional[TreeNode], p: Optional[TreeNode], q: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root or not p or not q:
            return False
        if p is root or q is root:
            return root
        while root:
            if q.val < root.val and p.val < root.val:
                root = root.left
            elif q.val > root.val and p.val > root.val:
                root = root.right
            else:
                return root
