# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        index = {val: i for i, val in enumerate(inorder)}   # value -> position in inorder
        post_idx = len(postorder) - 1

        def build(lo, hi):
            nonlocal post_idx
            if lo > hi:
                return None

            root_val = postorder[post_idx]
            post_idx -= 1
            root = TreeNode(root_val)

            mid = index[root_val]
            root.right = build(mid + 1, hi)     # right first, because we read postorder backwards
            root.left = build(lo, mid - 1)
            return root

        return build(0, len(inorder) - 1)