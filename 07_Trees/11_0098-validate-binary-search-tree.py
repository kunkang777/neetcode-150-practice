# 98. Validate Binary Search Tree (Medium)
# https://leetcode.com/problems/validate-binary-search-tree/
# https://neetcode.io/problems/valid-binary-search-tree/question

"""
QUESTION

Return True if a binary tree is a valid binary search tree. At every node,
everything on the left side must be smaller than the node and everything on the
right side must be bigger. Equal values are not allowed.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [2, 1, 3]
    Answer: True

Example 2:
    root = [5, 1, 4, None, None, 3, 6]
    Answer: False

Example 3:
    root = [2, 2, 2]
    Answer: False

Limits:
    1 <= number of nodes <= 10,000
    -10^9 <= node.val <= 10^9
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isValidBST(self, root: TreeNode) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),
    ([2, 2, 2], False),
    ([5, 4, 6, None, None, 3, 7], False),
]


def call(root):
    return Solution().isValidBST(tree(root))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right
# class Solution:
#     def isValidBST(self, root: TreeNode) -> bool:
#         def valid(node, left, right):
#             if not node:
#                 return True
#             if not (left < node.val < right):
#                 return False
#
#             return valid(node.left, left, node.val) and valid(
#                 node.right, node.val, right
#             )
#
#         return valid(root, float("-inf"), float("inf"))
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
