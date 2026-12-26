# 100. Same Tree (Easy)
# https://leetcode.com/problems/same-tree/
# https://neetcode.io/problems/same-binary-tree/question

"""
QUESTION

p and q are the roots of two binary trees. Return True if the trees have the
same shape and the same values in the same places. Otherwise return False.

Trees are written level by level below, with None for a missing child.

Example 1:
    p = [1, 2, 3]
    q = [1, 2, 3]
    Answer: True

Example 2:
    p = [1, 2]
    q = [1, None, 2]
    Answer: False

Example 3:
    p = [1, 2, 1]
    q = [1, 1, 2]
    Answer: False

Limits:
    0 <= nodes in each tree <= 100
    -100 <= node.val <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3], [1, 2, 3], True),
    ([1, 2], [1, None, 2], False),
    ([1, 2, 1], [1, 1, 2], False),
    ([], [], True),
]


def call(p, q):
    return Solution().isSameTree(tree(p), tree(q))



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
#     def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
#         if not p and not q:
#             return True
#         if p and q and p.val == q.val:
#             return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
#         else:
#             return False
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
