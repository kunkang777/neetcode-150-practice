# 102. Binary Tree Level Order Traversal (Medium)
# https://leetcode.com/problems/binary-tree-level-order-traversal/
# https://neetcode.io/problems/level-order-traversal-of-binary-tree/question

"""
QUESTION

Return the values of a binary tree level by level from the top, as a list of
lists. Each inner list is one level, read left to right.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [3, 9, 20, None, None, 15, 7]
    Answer: [[3], [9, 20], [15, 7]]

Example 2:
    root = [1]
    Answer: [[1]]

Example 3:
    root = []
    Answer: []

Limits:
    0 <= number of nodes <= 2000
    -1000 <= node.val <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def levelOrder(self, root: TreeNode) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
    ([1], [[1]]),
    ([], []),
]


def call(root):
    return Solution().levelOrder(tree(root))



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
#     def levelOrder(self, root: TreeNode) -> List[List[int]]:
#         res = []
#         q = collections.deque()
#         if root:
#             q.append(root)
#
#         while q:
#             val = []
#
#             for i in range(len(q)):
#                 node = q.popleft()
#                 val.append(node.val)
#                 if node.left:
#                     q.append(node.left)
#                 if node.right:
#                     q.append(node.right)
#             res.append(val)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
