# 743. Network Delay Time (Medium)
# https://leetcode.com/problems/network-delay-time/
# https://neetcode.io/problems/network-delay-time/question

"""
QUESTION

A network has n nodes, numbered from 1 to n. Each [u, v, t] in times is a
one-way link from u to v that takes t time to cross. A signal is sent from node
k. Return the time it takes until every node has received it, or -1 if some node
never does.

Example 1:
    times = [
        [2, 1, 1],
        [2, 3, 1],
        [3, 4, 1],
    ]
    n = 4
    k = 2
    Answer: 2

Example 2:
    times = [[1, 2, 1]]
    n = 2
    k = 1
    Answer: 1

Example 3:
    times = [[1, 2, 1]]
    n = 2
    k = 2
    Answer: -1

Limits:
    1 <= k <= n <= 100
    1 <= len(times) <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2, 2),
    ([[1, 2, 1]], 2, 1, 1),
    ([[1, 2, 1]], 2, 2, -1),
]


def call(times, n, k):
    return Solution().networkDelayTime(times, n, k)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
#         edges = collections.defaultdict(list)
#         for u, v, w in times:
#             edges[u].append((v, w))
#
#         minHeap = [(0, k)]
#         visit = set()
#         t = 0
#         while minHeap:
#             w1, n1 = heapq.heappop(minHeap)
#             if n1 in visit:
#                 continue
#             visit.add(n1)
#             t = w1
#
#             for n2, w2 in edges[n1]:
#                 if n2 not in visit:
#                     heapq.heappush(minHeap, (w1 + w2, n2))
#         return t if len(visit) == n else -1
#
#         # O(E * logV)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
