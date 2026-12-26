# 105. Construct Binary Tree From Preorder and Inorder Traversal (Medium)
# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
# https://neetcode.io/problems/binary-tree-from-preorder-and-inorder-traversal/question

"""
QUESTION

You get two lists of the same binary tree's values: preorder (node, then left
side, then right side) and inorder (left side, then node, then right side). All
values are different. Rebuild the tree and return its root.

Example 1:
    preorder = [3, 9, 20, 15, 7]
    inorder = [9, 3, 15, 20, 7]
    Answer: [3, 9, 20, None, None, 15, 7]

Example 2:
    preorder = [-1]
    inorder = [-1]
    Answer: [-1]

Example 3:
    preorder = [1, 2]
    inorder = [2, 1]
    Answer: [1, 2]

Limits:
    1 <= number of nodes <= 2001
    -1000 <= node.val <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [3, 9, 20, None, None, 15, 7]),
    ([-1], [-1], [-1]),
    ([1, 2], [2, 1], [1, 2]),
]


def call(preorder, inorder):
    return tree_to_list(Solution().buildTree(preorder, inorder))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
#         if not preorder or not inorder:
#             return None
#
#         root = TreeNode(preorder[0])
#         mid = inorder.index(preorder[0])
#         root.left = self.buildTree(preorder[1 : mid + 1], inorder[:mid])
#         root.right = self.buildTree(preorder[mid + 1 :], inorder[mid + 1 :])
#         return root
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
