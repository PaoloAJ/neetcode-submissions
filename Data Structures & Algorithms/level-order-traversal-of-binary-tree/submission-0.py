# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

"""
Understand
- input: binary tree
- ouput: 2d array
constraints:
* Can be an empty tree
* Node values can be negative and positive

Match
- BFS

Plan
- BFS:
    - queue (initialized with root)
    - append(traverse through first layer children first)
* Traverse using bfs
* count levels and append each level to the result array


"""


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res = []
        queue = deque()
        queue.append(root)

        while queue:
            level_size = len(queue)
            curr_level_nodes = []
            for i in range(level_size):
                node = queue.popleft()
                curr_level_nodes.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            res.append(curr_level_nodes)
        
        return res
        




        