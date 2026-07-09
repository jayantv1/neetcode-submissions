# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is not None:
            return False
        elif p is None and q is None:
           return True
        
        stack = [(p, q)]
        while stack:
            n1, n2 = stack.pop()
            if n1 is None and n2 is None:
                continue
            elif n1 is not None and n2 is None:
                return False
            elif n1 is None and n2 is not None:
                return False
            elif n1.val != n2.val:
                return False
            stack.append((n1.left, n2.left))
            stack.append((n1.right, n2.right))
        return True
        