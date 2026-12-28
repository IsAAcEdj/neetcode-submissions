# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0

        def dfs(root, largest_parent):
            if not root:
                return 0
            if root.val >= largest_parent:
                left = dfs(root.left, root.val)
                right = dfs(root.right, root.val)
                return 1 + left + right
            else:
                left = dfs(root.left, largest_parent)
                right = dfs(root.right, largest_parent)
                return left + right
        
        return dfs(root, -100000)