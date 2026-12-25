# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dia(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        left = max(0, self.dia(root.left))
        right = max(0, self.dia(root.right))
        self.ans = max(self.ans, left + right + root.val)
        return max(left, right) + root.val


    def maxPathSum(self, root: TreeNode | None) -> int:
        self.ans = float("-inf")
        self.dia(root)
        return self.ans
        