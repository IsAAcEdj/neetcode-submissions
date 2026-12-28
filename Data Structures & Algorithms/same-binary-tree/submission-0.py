# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def dfs(rootp, rootq):
            if not rootp and rootq or not rootq and rootp:
                return False
            if not rootp and not rootq:
                return True
            if rootp.val != rootq.val:
                return False
            right = dfs(rootp.right, rootq.right)
            left = dfs(rootp.left, rootq.left)
            if not left or not right:
                return False
            else:
                return True
        return dfs(p, q)
             