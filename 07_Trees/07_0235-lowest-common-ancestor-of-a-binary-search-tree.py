# 235. Lowest Common Ancestor of a Binary Search Tree (Medium)
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
# https://neetcode.io/problems/lowest-common-ancestor-in-binary-search-tree/question

"""
QUESTION

root is a binary search tree, and p and q are two of its nodes. Return their
lowest common ancestor: the deepest node that has both of them below it. A node
counts as being below itself, so the answer can be p or q.

The tests show p, q and the answer by their values, but your function receives
and returns nodes.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
    p = 2
    q = 8
    Answer: 6

Example 2:
    root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
    p = 2
    q = 4
    Answer: 2

Example 3:
    root = [2, 1]
    p = 2
    q = 1
    Answer: 2

Limits:
    2 <= number of nodes <= 10,000
    All values are different
    p and q are different and both in the tree
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8, 6),
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4, 2),
    ([2, 1], 2, 1, 2),
]


def call(values, p, q):
    root = tree(values)
    return Solution().lowestCommonAncestor(root, find_node(root, p), find_node(root, q)).val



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
#     def lowestCommonAncestor(
#         self, root: "TreeNode", p: "TreeNode", q: "TreeNode"
#     ) -> "TreeNode":
#         while True:
#             if root.val < p.val and root.val < q.val:
#                 root = root.right
#             elif root.val > p.val and root.val > q.val:
#                 root = root.left
#             else:
#                 return root
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
