# 199. Binary Tree Right Side View (Medium)
# https://leetcode.com/problems/binary-tree-right-side-view/
# https://neetcode.io/problems/binary-tree-right-side-view/question

"""
QUESTION

Imagine standing to the right of a binary tree and looking at it. Return the
values you can see from top to bottom, which is the last node on each level.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [1, 2, 3, None, 5, None, 4]
    Answer: [1, 3, 4]

Example 2:
    root = [1, None, 3]
    Answer: [1, 3]

Example 3:
    root = []
    Answer: []

Limits:
    0 <= number of nodes <= 100
    -100 <= node.val <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def rightSideView(self, root: TreeNode) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
    ([1, None, 3], [1, 3]),
    ([], []),
    ([1, 2], [1, 2]),
]


def call(root):
    return Solution().rightSideView(tree(root))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right
# class Solution:
#     def rightSideView(self, root: TreeNode) -> List[int]:
#         res = []
#         q = collections.deque([root])
#
#         while q:
#             rightSide = None
#             qLen = len(q)
#
#             for i in range(qLen):
#                 node = q.popleft()
#                 if node:
#                     rightSide = node
#                     q.append(node.left)
#                     q.append(node.right)
#             if rightSide:
#                 res.append(rightSide.val)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
