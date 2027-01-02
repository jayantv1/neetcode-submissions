# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.count = 0

    def dfs(self, root, left_height, right_height) -> None:
        if not root:
            return
        
        print("diff", abs(left_height - right_height))
        if abs(left_height - right_height) > 1:
            self.count += 1
            return False
        else:
            left_height = self.height(root.left)
            right_height = self.height(root.right)


            self.dfs(root.left, left_height, right_height)
            self.dfs(root.right, left_height, right_height)
        
            if self.count == 0:
                return True
            else:
                return False

    def height(self, root) -> int:
        if not root:
            return 0

        return 1 + max(self.height(root.left), self.height(root.right))


    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        left_height = self.height(root.left)
        right_height = self.height(root.right)

        return self.dfs(root, left_height, right_height)

