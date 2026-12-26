# 124. Binary Tree Maximum Path Sum (Hard)
# https://leetcode.com/problems/binary-tree-maximum-path-sum/
# https://neetcode.io/problems/binary-tree-maximum-path-sum/question

"""
QUESTION

A path is a chain of connected nodes in a binary tree that uses each node at
most once. It can start and end anywhere and doesn't have to go through the
root. Return the largest sum of values that any path with at least one node can
have.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [1, 2, 3]
    Answer: 6

Example 2:
    root = [-10, 9, 20, None, None, 15, 7]
    Answer: 42

Example 3:
    root = [-3]
    Answer: -3

Limits:
    1 <= number of nodes <= 30,000
    -1000 <= node.val <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def maxPathSum(self, root: TreeNode) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3], 6),
    ([-10, 9, 20, None, None, 15, 7], 42),
    ([-3], -3),
    ([2, -1], 2),
]


def call(root):
    return Solution().maxPathSum(tree(root))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right
# class Solution:
#     def maxPathSum(self, root: TreeNode) -> int:
#         res = [root.val]
#
#         # return max path sum without split
#         def dfs(root):
#             if not root:
#                 return 0
#
#             leftMax = dfs(root.left)
#             rightMax = dfs(root.right)
#             leftMax = max(leftMax, 0)
#             rightMax = max(rightMax, 0)
#
#             # compute max path sum WITH split
#             res[0] = max(res[0], root.val + leftMax + rightMax)
#             return root.val + max(leftMax, rightMax)
#
#         dfs(root)
#         return res[0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
