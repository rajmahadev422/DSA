# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def height(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        return max(self.height(root.left), self.height(root.right)) + 1

    def maxDepth(self, root: TreeNode | None) -> int:
        return self.height(root)