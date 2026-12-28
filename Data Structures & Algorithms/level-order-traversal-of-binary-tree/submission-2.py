# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        i = 1
        j = i
        missing = 0
        q = deque([root])
        while q:
            if not root:
                return res
            res.append([])
            for n in range(j):
                cur = q.popleft()
                res[-1].append(cur.val)
                if not cur.left:
                    missing += 1
                else:
                    q.append(cur.left)
                if not cur.right:
                    missing += 1
                else:
                    q.append(cur.right)
            i *= 2
            j = len(q)
            missing = 0
        return res
