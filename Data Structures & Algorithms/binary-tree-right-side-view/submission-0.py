# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
Understanding
given: root of binary tree
output: list of node.vals
debrief: find all the nodes that are visible when tree is turned on its "right" side. (Farthest right node on each level)
constraints: # of nodes: [0 <= 100], node.val range: [-100, 100]
- root will always be a right node (nothing is blocking it)

Brainstorm
- BFS
    - right most node
- DFS

Plan
- Use DFS?

- Use BFS
    - each level, append the last (rightmost node.val) to the result
        - regular bfs (using queue)
        - for loop within the while loop to loop through all the nodes on that level


"""
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        output = []
        queue = deque([root])
        while queue:
            level_size = len(queue)
            for i in range(level_size):
                node = queue.popleft()
                if i == level_size - 1:
                    output.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        
        return output
                
            





        