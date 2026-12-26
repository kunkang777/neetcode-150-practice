# 323. Number of Connected Components in An Undirected Graph (Medium)
# https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/
# https://neetcode.io/problems/count-connected-components/question

"""
QUESTION

A graph has n nodes, numbered from 0, and edges is a list of two-way links [a,
b]. Return the number of separate connected groups. A node with no links is a
group by itself.

Example 1:
    n = 5
    edges = [[0, 1], [1, 2], [3, 4]]
    Answer: 2

Example 2:
    n = 5
    edges = [[0, 1], [1, 2], [2, 3], [3, 4]]
    Answer: 1

Example 3:
    n = 4
    edges = []
    Answer: 4

Limits:
    1 <= n <= 2000
    0 <= len(edges) <= 5000
    No repeated links, and no node links to itself
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (5, [[0, 1], [1, 2], [3, 4]], 2),
    (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 1),
    (4, [], 4),
]


def call(n, edges):
    return Solution().countComponents(n, edges)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class UnionFind:
#     def __init__(self):
#         self.f = {}
#
#     def findParent(self, x):
#         y = self.f.get(x, x)
#         if x != y:
#             y = self.f[x] = self.findParent(y)
#         return y
#
#     def union(self, x, y):
#         self.f[self.findParent(x)] = self.findParent(y)
#
#
# class Solution:
#     def countComponents(self, n: int, edges: List[List[int]]) -> int:
#         dsu = UnionFind()
#         for a, b in edges:
#             dsu.union(a, b)
#         return len(set(dsu.findParent(x) for x in range(n)))
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
