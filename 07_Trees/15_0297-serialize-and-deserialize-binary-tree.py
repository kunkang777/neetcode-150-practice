# 297. Serialize and Deserialize Binary Tree (Hard)
# https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
# https://neetcode.io/problems/serialize-and-deserialize-binary-tree/question

"""
QUESTION

Write two functions that work as a pair:
- serialize(root) turns a binary tree into a string.
- deserialize(data) turns that string back into the same tree.

You can choose any string format. The tests only check that the tree comes back
unchanged.

Trees are written level by level below, with None for a missing child.

Example 1:
    root = [1, 2, 3, None, None, 4, 5]
    Answer: [1, 2, 3, None, None, 4, 5]

Example 2:
    root = []
    Answer: []

Example 3:
    root = [1]
    Answer: [1]

Limits:
    0 <= number of nodes <= 10,000
    -1000 <= node.val <= 1000
"""

from __future__ import annotations

from _helpers import *


class Codec:
    def serialize(self, root):
        # write your answer here
        pass

    def deserialize(self, data):
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
# Your tree is serialized, deserialized, and must come back unchanged.
TESTS = [
    ([1, 2, 3, None, None, 4, 5], [1, 2, 3, None, None, 4, 5]),
    ([], []),
    ([1], [1]),
    ([-1, None, 2, None, 3], [-1, None, 2, None, 3]),
]


def call(values):
    codec = Codec()
    data = codec.serialize(tree(values))
    if not isinstance(data, str):
        return "serialize() must return a string"
    return tree_to_list(codec.deserialize(data))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for a binary tree node.
# # class TreeNode(object):
# #     def __init__(self, x):
# #         self.val = x
# #         self.left = None
# #         self.right = None
#
#
# class Codec:
#     def serialize(self, root):
#         res = []
#
#         def dfs(node):
#             if not node:
#                 res.append("N")
#                 return
#             res.append(str(node.val))
#             dfs(node.left)
#             dfs(node.right)
#
#         dfs(root)
#         return ",".join(res)
#
#     def deserialize(self, data):
#         vals = data.split(",")
#
#         def dfs():
#             val = vals.pop(0)
#             if val == "N":
#                 return None
#             node = TreeNode(val=int(val))
#             node.left = dfs()
#             node.right = dfs()
#             return node
#
#         return dfs()
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
