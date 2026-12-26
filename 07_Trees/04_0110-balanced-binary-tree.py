# 110. Balanced Binary Tree (Easy)
# https://leetcode.com/problems/balanced-binary-tree/
# https://neetcode.io/problems/balanced-binary-tree/question

"""
QUESTION

Return True if a binary tree is height-balanced, meaning that at every node the
heights of the left and right sides differ by at most 1. Otherwise return False.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [3, 9, 20, None, None, 15, 7]
    Answer: True

Example 2:
    root = [1, 2, 2, 3, 3, None, None, 4, 4]
    Answer: False

Example 3:
    root = []
    Answer: True

Limits:
    0 <= number of nodes <= 1000
    -1000 <= node.val <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 9, 20, None, None, 15, 7], True),
    ([1, 2, 2, 3, 3, None, None, 4, 4], False),
    ([], True),
]


def call(root):
    return Solution().isBalanced(tree(root))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right
# class Solution:
#     def isBalanced(self, root: Optional[TreeNode]) -> bool:
#         def dfs(root):
#             if not root:
#                 return [True, 0]
#
#             left, right = dfs(root.left), dfs(root.right)
#             balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1
#             return [balanced, 1 + max(left[1], right[1])]
#
#         return dfs(root)[0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
