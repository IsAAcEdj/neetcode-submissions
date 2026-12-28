# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def dfs(root, sub):
            nonlocal subRoot
            if not sub:
                print("1")
                return True
            if not root and sub:
                print("2")
                return False
            left = is_same(root, subRoot)
            right = is_same(root, subRoot)
            if left or right:
                return True
            else:
                right = dfs(root.right, subRoot)
                left = dfs(root.left, subRoot)
                if left or right:
                    return True
                else:
                    return False

        def is_same(rootp, rootq):
            if not rootp and rootq or rootp and not rootq:
                return False
            if not rootq:
                return True
            if rootp.val != rootq.val:
                return False
            right = is_same(rootp.right, rootq.right)
            left = is_same(rootp.left, rootq.left)
            if not left or not right:
                return False
            else:
                return True

        return dfs(root, subRoot)

