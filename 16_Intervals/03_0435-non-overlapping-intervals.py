# 435. Non Overlapping Intervals (Medium)
# https://leetcode.com/problems/non-overlapping-intervals/
# https://neetcode.io/problems/non-overlapping-intervals/question

"""
QUESTION

intervals is a list of [start, end] pairs. Return the fewest you must remove so
that none of the rest overlap. Intervals that only touch, like [1, 2] and [2,
3], do not overlap here.

Example 1:
    intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]
    Answer: 1

Example 2:
    intervals = [[1, 2], [1, 2], [1, 2]]
    Answer: 2

Example 3:
    intervals = [[1, 2], [2, 3]]
    Answer: 0

Limits:
    1 <= len(intervals) <= 100,000
    -50,000 <= start < end <= 50,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 2], [2, 3], [3, 4], [1, 3]], 1),
    ([[1, 2], [1, 2], [1, 2]], 2),
    ([[1, 2], [2, 3]], 0),
]


def call(intervals):
    return Solution().eraseOverlapIntervals(intervals)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
#         intervals.sort()
#         res = 0
#         prevEnd = intervals[0][1]
#         for start, end in intervals[1:]:
#             if start >= prevEnd:
#                 prevEnd = end
#             else:
#                 res += 1
#                 prevEnd = min(end, prevEnd)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
