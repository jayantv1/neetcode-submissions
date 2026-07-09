# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False

        stack = [root]
        while stack:
            node = stack.pop()
            if node.val == subRoot.val and self.isTree(node, subRoot):
                return True
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return False  
    def isTree(self, node: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        pair = [(node, subRoot)]
        while pair:
            n1, n2 = pair.pop()
            if (n1 is None) != (n2 is None):
                return False
            if n1 is None and n2 is None:
                continue
            if n1.val != n2.val:
                return False
            pair.append((n1.left, n2.left))
            pair.append((n1.right, n2.right))
        return True


        
        


