# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        res = []

        def dfs(root, depth, maxdepth):
                    nonlocal res
                    if not root:
                        return maxdepth
                    elif depth >= maxdepth:
                        res.append(root.val)
                    right = dfs(root.right, depth + 1, maxdepth)
                    maxdepth = len(res)
                    left = dfs(root.left, depth + 1, maxdepth)
                    return max(left, right)




        if root:

            res.append(root.val)
            maxdepth = dfs(root.right, 1, 0)
            x = dfs(root.left, 1, maxdepth)

        return res

        
