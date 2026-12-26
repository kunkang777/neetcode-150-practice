# 261. Graph Valid Tree (Medium)
# https://leetcode.com/problems/graph-valid-tree/
# https://neetcode.io/problems/valid-tree/question

"""
QUESTION

A graph has n nodes, numbered from 0, and edges is a list of two-way links [a,
b]. Return True if the graph is a tree, meaning everything is connected and
there are no loops. Otherwise return False.

Example 1:
    n = 5
    edges = [[0, 1], [0, 2], [0, 3], [1, 4]]
    Answer: True

Example 2:
    n = 5
    edges = [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]
    Answer: False

Example 3:
    n = 1
    edges = []
    Answer: True

Limits:
    1 <= n <= 2000
    0 <= len(edges) <= 5000
    No repeated links, and no node links to itself
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def validTree(self, n, edges):
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (5, [[0, 1], [0, 2], [0, 3], [1, 4]], True),
    (5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]], False),
    (1, [], True),
    (4, [[0, 1], [2, 3]], False),
]


def call(n, edges):
    return Solution().validTree(n, edges)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Problem is free on Lintcode
# class Solution:
#     """
#     @param n: An integer
#     @param edges: a list of undirected edges
#     @return: true if it's a valid tree, or false
#     """
#
#     def validTree(self, n, edges):
#         if not n:
#             return True
#         adj = {i: [] for i in range(n)}
#         for n1, n2 in edges:
#             adj[n1].append(n2)
#             adj[n2].append(n1)
#
#         visit = set()
#
#         def dfs(i, prev):
#             if i in visit:
#                 return False
#
#             visit.add(i)
#             for j in adj[i]:
#                 if j == prev:
#                     continue
#                 if not dfs(j, i):
#                     return False
#             return True
#
#         return dfs(0, -1) and n == len(visit)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
