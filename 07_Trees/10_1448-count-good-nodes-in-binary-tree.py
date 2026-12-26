# 1448. Count Good Nodes in Binary Tree (Medium)
# https://leetcode.com/problems/count-good-nodes-in-binary-tree/
# https://neetcode.io/problems/count-good-nodes-in-binary-tree/question

"""
QUESTION

In a binary tree, call a node good if no node on the path from the root to it
has a bigger value. Return the number of good nodes. The root is always good.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [3, 1, 4, 3, None, 1, 5]
    Answer: 4

Example 2:
    root = [3, 3, None, 4, 2]
    Answer: 3

Example 3:
    root = [1]
    Answer: 1

Limits:
    1 <= number of nodes <= 100,000
    -100 <= node.val <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 1, 4, 3, None, 1, 5], 4),
    ([3, 3, None, 4, 2], 3),
    ([1], 1),
]


def call(root):
    return Solution().goodNodes(tree(root))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right
# class Solution:
#     def goodNodes(self, root: TreeNode) -> int:
#         def dfs(node, maxVal):
#             if not node:
#                 return 0
#
#             res = 1 if node.val >= maxVal else 0
#             maxVal = max(maxVal, node.val)
#             res += dfs(node.left, maxVal)
#             res += dfs(node.right, maxVal)
#             return res
#
#         return dfs(root, root.val)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
