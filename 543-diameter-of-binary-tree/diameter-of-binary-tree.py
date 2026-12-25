# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameter(self, root: TreeNode | None) -> list[int]:
        if not root:
            return [0, 0]
        left = self.diameter(root.left)
        right = self.diameter(root.right)

        return [max(left[0], right[0], left[1] + right[1] + 1), max(left[1], right[1]) + 1]

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return self.diameter(root)[0] - 1