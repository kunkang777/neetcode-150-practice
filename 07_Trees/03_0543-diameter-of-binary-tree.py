# 543. Diameter of Binary Tree (Easy)
# https://leetcode.com/problems/diameter-of-binary-tree/
# https://neetcode.io/problems/binary-tree-diameter/question

"""
QUESTION

Return the diameter of a binary tree: the number of links on the longest path
between any two nodes. The path doesn't have to go through the root.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [1, 2, 3, 4, 5]
    Answer: 3

Example 2:
    root = [1, 2]
    Answer: 1

Example 3:
    root = [1]
    Answer: 0

Limits:
    1 <= number of nodes <= 10,000
    -100 <= node.val <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 4, 5], 3),
    ([1, 2], 1),
    ([1], 0),
]


def call(root):
    return Solution().diameterOfBinaryTree(tree(root))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right
# class Solution:
#     def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
#         res = 0
#
#         def dfs(root):
#             nonlocal res
#
#             if not root:
#                 return 0
#             left = dfs(root.left)
#             right = dfs(root.right)
#             res = max(res, left + right)
#
#             return 1 + max(left, right)
#
#         dfs(root)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
