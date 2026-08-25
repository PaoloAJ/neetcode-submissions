# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
Understanding
input: binary tree
output: int (# of good nodes)
what is a good node? Largest node in that path from the root
notice:
- root is always a good node
constraints: # of nodes: [1, 100], node.val: [-100, 100]
(we should always expect at least 1 good node, because the root is guranteed)

Brainstorm
- DFS

Plan
- Use DFS


"""

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        goodNodes = 0
        # currMax = root.val
        def dfs(node, currMax):
            # nonlocal currMax
            nonlocal goodNodes
            if node.val >= currMax:
                goodNodes += 1
                currMax = node.val
            if node.left:
                dfs(node.left, currMax)
            if node.right:
                dfs(node.right, currMax)

        dfs(root, root.val)
        return goodNodes




        