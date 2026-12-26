# 1584. Min Cost to Connect All Points (Medium)
# https://leetcode.com/problems/min-cost-to-connect-all-points/
# https://neetcode.io/problems/min-cost-to-connect-points/question

"""
QUESTION

points is a list of different [x, y] positions. Connecting two points costs |x1
- x2| + |y1 - y2|. Return the lowest total cost that connects all the points, so
that you can get from any point to any other.

Example 1:
    points = [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]
    Answer: 20

Example 2:
    points = [[3, 12], [-2, 5], [-4, 1]]
    Answer: 18

Example 3:
    points = [[0, 0]]
    Answer: 0

Limits:
    1 <= len(points) <= 1000
    -1,000,000 <= x, y <= 1,000,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]], 20),
    ([[3, 12], [-2, 5], [-4, 1]], 18),
    ([[0, 0]], 0),
]


def call(points):
    return Solution().minCostConnectPoints(points)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def minCostConnectPoints(self, points: List[List[int]]) -> int:
#         N = len(points)
#         adj = {i: [] for i in range(N)}  # i : list of [cost, node]
#         for i in range(N):
#             x1, y1 = points[i]
#             for j in range(i + 1, N):
#                 x2, y2 = points[j]
#                 dist = abs(x1 - x2) + abs(y1 - y2)
#                 adj[i].append([dist, j])
#                 adj[j].append([dist, i])
#
#         # Prim's
#         res = 0
#         visit = set()
#         minH = [[0, 0]]  # [cost, point]
#         while len(visit) < N:
#             cost, i = heapq.heappop(minH)
#             if i in visit:
#                 continue
#             res += cost
#             visit.add(i)
#             for neiCost, nei in adj[i]:
#                 if nei not in visit:
#                     heapq.heappush(minH, [neiCost, nei])
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
