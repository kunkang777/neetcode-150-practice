# 104. Maximum Depth of Binary Tree (Easy)
# https://leetcode.com/problems/maximum-depth-of-binary-tree/
# https://neetcode.io/problems/depth-of-binary-tree/question

"""
QUESTION

Return the depth of a binary tree: the number of nodes on the longest path from
the root down to a leaf. An empty tree has depth 0.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [3, 9, 20, None, None, 15, 7]
    Answer: 3

Example 2:
    root = [1, None, 2]
    Answer: 2

Example 3:
    root = []
    Answer: 0

Limits:
    0 <= number of nodes <= 100
    -100 <= node.val <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def maxDepth(self, root: TreeNode) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 9, 20, None, None, 15, 7], 3),
    ([1, None, 2], 2),
    ([], 0),
    ([1], 1),
]


def call(root):
    return Solution().maxDepth(tree(root))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # RECURSIVE DFS
# class Solution:
#     def maxDepth(self, root: TreeNode) -> int:
#         if not root:
#             return 0
#
#         return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
#
#
# # ITERATIVE DFS
# class Solution:
#     def maxDepth(self, root: TreeNode) -> int:
#         stack = [[root, 1]]
#         res = 0
#
#         while stack:
#             node, depth = stack.pop()
#
#             if node:
#                 res = max(res, depth)
#                 stack.append([node.left, depth + 1])
#                 stack.append([node.right, depth + 1])
#         return res
#
#
# # BFS
# class Solution:
#     def maxDepth(self, root: TreeNode) -> int:
#         q = deque()
#         if root:
#             q.append(root)
#
#         level = 0
#
#         while q:
#
#             for i in range(len(q)):
#                 node = q.popleft()
#                 if node.left:
#                     q.append(node.left)
#                 if node.right:
#                     q.append(node.right)
#             level += 1
#         return level
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
