class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # res = 0
        def helper(node):
            if not node:
                return None
            
            if node.val > p.val and node.val > q.val:
                return helper(node.left)
            elif node.val < p.val and node.val < q.val:
                return helper(node.right)
            else:
                return node
            
        return helper(root)