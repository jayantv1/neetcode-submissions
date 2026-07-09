# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        visited = []
        # Initialized the queue to be root node
        queue = deque([root])
        # Traverse for as long as queue is not empty
        while queue:
            # Collect all nodes of queue
            level_size = len(queue)
            #Create new checker called result inside while loop used to append unseen nodes
            result = []
            #Traverse all nodes in the root
            for item in range(level_size):
                node = queue.popleft()
                #Check if the root has a left child
                if node: 
                    #If node is not a null value, append the value of the node
                    result.append(node.val)
                    # Next, append the left child of the node to the visited checker
                    queue.append(node.left)
                    #Append the right child to the visited checker
                    queue.append(node.right)
            if result:
                visited.append(result)
        return visited