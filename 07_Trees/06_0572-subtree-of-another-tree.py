# 572. Subtree of Another Tree (Easy)
# https://leetcode.com/problems/subtree-of-another-tree/
# https://neetcode.io/problems/subtree-of-a-binary-tree/question

"""
QUESTION

Return True if the tree subRoot appears inside the tree root. It has to match a
node of root together with everything below that node, with the same shape and
values. Otherwise return False.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [3, 4, 5, 1, 2]
    subRoot = [4, 1, 2]
    Answer: True

Example 2:
    root = [3, 4, 5, 1, 2, None, None, None, None, 0]
    subRoot = [4, 1, 2]
    Answer: False

Example 3:
    root = [1, 1]
    subRoot = [1]
    Answer: True

Limits:
    1 <= nodes in root <= 2000
    1 <= nodes in subRoot <= 1000
    -10,000 <= node.val <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 4, 5, 1, 2], [4, 1, 2], True),
    ([3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2], False),
    ([1, 1], [1], True),
]


def call(root, subRoot):
    return Solution().isSubtree(tree(root), tree(subRoot))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right
# class Solution:
#     def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
#         if not subRoot:
#             return True
#         if not root:
#             return False
#
#         if self.isSameTree(root, subRoot):
#             return True
#         return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
#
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
