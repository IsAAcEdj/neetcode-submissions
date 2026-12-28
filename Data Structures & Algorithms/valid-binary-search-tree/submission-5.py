# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        

        def dfs(root, maxleft, maxright):
            if not root:
                return True
            if root.val >= maxright:
                return False
            elif root.val <= maxleft:
                return False
            left = dfs(root.left, maxleft, root.val)
            right = dfs(root.right, root.val, maxright)
            return left and right

        return dfs(root, -1000000000, 1000000000)