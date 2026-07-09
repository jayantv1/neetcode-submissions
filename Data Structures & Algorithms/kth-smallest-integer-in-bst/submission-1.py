# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            return None
        #Start traversing the tree at the root value
        position = k
        curr = root
        stack = []
        while True:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            position -= 1
            if position == 0:
                return curr.val
            curr = curr.right