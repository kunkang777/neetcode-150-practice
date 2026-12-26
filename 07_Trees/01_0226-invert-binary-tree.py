# 226. Invert Binary Tree (Easy)
# https://leetcode.com/problems/invert-binary-tree/
# https://neetcode.io/problems/invert-a-binary-tree/question

"""
QUESTION

Flip a binary tree left to right, so that every node's left and right children
are swapped. Return the root.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [4, 2, 7, 1, 3, 6, 9]
    Answer: [4, 7, 2, 9, 6, 3, 1]

Example 2:
    root = [2, 1, 3]
    Answer: [2, 3, 1]

Example 3:
    root = []
    Answer: []

Limits:
    0 <= number of nodes <= 100
    -100 <= node.val <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
    ([2, 1, 3], [2, 3, 1]),
    ([], []),
]


def call(root):
    return tree_to_list(Solution().invertTree(tree(root)))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right
# class Solution:
#     def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
#         if not root:
#             return None
#
#         # swap the children
#         root.left, root.right = root.right, root.left
#
#         # make 2 recursive calls
#         self.invertTree(root.left)
#         self.invertTree(root.right)
#         return root
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
