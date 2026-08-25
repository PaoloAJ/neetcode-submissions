# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0 # global variable
        def helper(node): # recursive function
            if not node:
                return 0

            leftHeight = helper(node.left)
            rightHeight = helper(node.right)

            self.diameter = max(self.diameter, leftHeight + rightHeight)

            return 1 + max(leftHeight, rightHeight)
        
        helper(root)
        return self.diameter
        
        