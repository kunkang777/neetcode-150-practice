# 787. Cheapest Flights Within K Stops (Medium)
# https://leetcode.com/problems/cheapest-flights-within-k-stops/
# https://neetcode.io/problems/cheapest-flight-path/question

"""
QUESTION

There are n cities, numbered from 0, and each flight [from, to, price] goes one
way. Return the cheapest price to get from src to dst with at most k stops in
between, or -1 if there is no such route.

Example 1:
    n = 4
    flights = [
        [0, 1, 100],
        [1, 2, 100],
        [2, 0, 100],
        [1, 3, 600],
        [2, 3, 200],
    ]
    src = 0
    dst = 3
    k = 1
    Answer: 700

Example 2:
    n = 3
    flights = [
        [0, 1, 100],
        [1, 2, 100],
        [0, 2, 500],
    ]
    src = 0
    dst = 2
    k = 1
    Answer: 200

Example 3:
    n = 3
    flights = [
        [0, 1, 100],
        [1, 2, 100],
        [0, 2, 500],
    ]
    src = 0
    dst = 2
    k = 0
    Answer: 500

Limits:
    1 <= n <= 100
    1 <= price <= 1000
    0 <= src, dst, k < n
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1, 700),
    (3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1, 200),
    (3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0, 500),
    (2, [], 0, 1, 0, -1),
]


def call(n, flights, src, dst, k):
    return Solution().findCheapestPrice(n, flights, src, dst, k)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def findCheapestPrice(
#         self, n: int, flights: List[List[int]], src: int, dst: int, k: int
#     ) -> int:
#         prices = [float("inf")] * n
#         prices[src] = 0
#
#         for i in range(k + 1):
#             tmpPrices = prices.copy()
#
#             for s, d, p in flights:  # s=source, d=dest, p=price
#                 if prices[s] == float("inf"):
#                     continue
#                 if prices[s] + p < tmpPrices[d]:
#                     tmpPrices[d] = prices[s] + p
#             prices = tmpPrices
#         return -1 if prices[dst] == float("inf") else prices[dst]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
