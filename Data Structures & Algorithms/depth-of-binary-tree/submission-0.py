# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        stack = [[root, 1]]
        res = 0
        if not root:
            return 0
        while stack:
            curNode, depth = stack.pop()
            if not curNode:
                continue
            stack.append([curNode.left, depth + 1])
            stack.append([curNode.right, depth + 1])
            if depth > res:
                res = depth
        return res