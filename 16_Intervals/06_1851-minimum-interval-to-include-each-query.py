# 1851. Minimum Interval to Include Each Query (Hard)
# https://leetcode.com/problems/minimum-interval-to-include-each-query/
# https://neetcode.io/problems/minimum-interval-including-query/question

"""
QUESTION

intervals is a list of [left, right] pairs. The size of an interval is right -
left + 1. For each number in queries, find the smallest interval that contains
it (left <= number <= right). Return a list of those sizes in the same order as
queries, using -1 where no interval contains the number.

Example 1:
    intervals = [[1, 4], [2, 4], [3, 6], [4, 4]]
    queries = [2, 3, 4, 5]
    Answer: [3, 3, 1, 4]

Example 2:
    intervals = [[2, 3], [2, 5], [1, 8], [20, 25]]
    queries = [2, 19, 5, 22]
    Answer: [2, -1, 4, 6]

Limits:
    1 <= len(intervals), len(queries) <= 100,000
    1 <= left <= right <= 10,000,000
    1 <= queries[j] <= 10,000,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5], [3, 3, 1, 4]),
    ([[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22], [2, -1, 4, 6]),
]


def call(intervals, queries):
    return Solution().minInterval(intervals, queries)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
#         intervals.sort()
#         minHeap = []
#         res = {}
#         i = 0
#         for q in sorted(queries):
#             while i < len(intervals) and intervals[i][0] <= q:
#                 l, r = intervals[i]
#                 heapq.heappush(minHeap, (r - l + 1, r))
#                 i += 1
#
#             while minHeap and minHeap[0][1] < q:
#                 heapq.heappop(minHeap)
#             res[q] = minHeap[0][0] if minHeap else -1
#         return [res[q] for q in queries]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
