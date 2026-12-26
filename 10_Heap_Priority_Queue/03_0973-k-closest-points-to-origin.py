# 973. K Closest Points to Origin (Medium)
# https://leetcode.com/problems/k-closest-points-to-origin/
# https://neetcode.io/problems/k-closest-points-to-origin/question

"""
QUESTION

points is a list of [x, y] positions. Return the k points closest to (0, 0) in a
straight line, in any order. The answer is always unique apart from its order.

Example 1:
    points = [[1, 3], [-2, 2]]
    k = 1
    Answer: [[-2, 2]]

Example 2:
    points = [[3, 3], [5, -1], [-2, 4]]
    k = 2
    Answer: [[3, 3], [-2, 4]]

Example 3:
    points = [[0, 1]]
    k = 1
    Answer: [[0, 1]]

Limits:
    1 <= k <= len(points) <= 10,000
    -100 <= x, y <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 3], [-2, 2]], 1, [[-2, 2]]),
    ([[3, 3], [5, -1], [-2, 4]], 2, [[3, 3], [-2, 4]]),
    ([[0, 1]], 1, [[0, 1]]),
]


def call(points, k):
    return Solution().kClosest(points, k)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
#         minHeap = []
#         for x, y in points:
#             dist = (x ** 2) + (y ** 2)
#             minHeap.append((dist, x, y))
#
#         heapq.heapify(minHeap)
#         res = []
#         for _ in range(k):
#             _, x, y = heapq.heappop(minHeap)
#             res.append((x, y))
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
