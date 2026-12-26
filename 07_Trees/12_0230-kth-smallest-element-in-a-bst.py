# 230. Kth Smallest Element in a Bst (Medium)
# https://leetcode.com/problems/kth-smallest-element-in-a-bst/
# https://neetcode.io/problems/kth-smallest-integer-in-bst/question

"""
QUESTION

Return the kth smallest value in a binary search tree. k starts at 1, so k = 1
means the smallest value.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [3, 1, 4, None, 2]
    k = 1
    Answer: 1

Example 2:
    root = [5, 3, 6, 2, 4, None, None, 1]
    k = 3
    Answer: 3

Example 3:
    root = [1]
    k = 1
    Answer: 1

Limits:
    1 <= k <= number of nodes <= 10,000
    0 <= node.val <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def kthSmallest(self, root: TreeNode, k: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 1, 4, None, 2], 1, 1),
    ([5, 3, 6, 2, 4, None, None, 1], 3, 3),
    ([1], 1, 1),
    ([50, 30, 70, 20, 40], 1, 20),
    ([50, 30, 70, 20, 40], 4, 50),
]


def call(root, k):
    return Solution().kthSmallest(tree(root), k)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, x):
# #         self.val = x
# #         self.left = None
# #         self.right = None
#
#
# class Solution:
#     def kthSmallest(self, root: TreeNode, k: int) -> int:
#         stack = []
#         curr = root
#
#         while stack or curr:
#             while curr:
#                 stack.append(curr)
#                 curr = curr.left
#             curr = stack.pop()
#             k -= 1
#             if k == 0:
#                 return curr.val
#             curr = curr.right
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
