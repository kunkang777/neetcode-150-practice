# 684. Redundant Connection (Medium)
# https://leetcode.com/problems/redundant-connection/
# https://neetcode.io/problems/redundant-connection/question

"""
QUESTION

A tree with nodes numbered from 1 to n had one extra link added to it, which
made a loop. edges lists all the links, including the extra one. Return a link
that can be removed to turn the graph back into a tree. If several would work,
return the one that comes last in edges.

Example 1:
    edges = [[1, 2], [1, 3], [2, 3]]
    Answer: [2, 3]

Example 2:
    edges = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
    Answer: [1, 4]

Limits:
    3 <= n = len(edges) <= 1000
    No repeated links, and no node links to itself
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 2], [1, 3], [2, 3]], [2, 3]),
    ([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [1, 4]),
]


def call(edges):
    return Solution().findRedundantConnection(edges)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
#         par = [i for i in range(len(edges) + 1)]
#         rank = [1] * (len(edges) + 1)
#
#         def find(n):
#             p = par[n]
#             while p != par[p]:
#                 par[p] = par[par[p]]
#                 p = par[p]
#             return p
#
#         # return False if already unioned
#         def union(n1, n2):
#             p1, p2 = find(n1), find(n2)
#
#             if p1 == p2:
#                 return False
#             if rank[p1] > rank[p2]:
#                 par[p2] = p1
#                 rank[p1] += rank[p2]
#             else:
#                 par[p1] = p2
#                 rank[p2] += rank[p1]
#             return True
#
#         for n1, n2 in edges:
#             if not union(n1, n2):
#                 return [n1, n2]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
