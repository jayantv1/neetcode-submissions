# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # def __init__(self):
    #     self.longest = 0

    # def dfs(self, root, path):
    #     if not root:
    #         self.longest = max(path, self.longest)
    #         path = 0
    #         return
        
    #     path += 1

    #     self.dfs(root.left, path)
    #     self.dfs(root.right, path)

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))