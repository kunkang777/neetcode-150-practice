# 57. Insert Interval (Medium)
# https://leetcode.com/problems/insert-interval/
# https://neetcode.io/problems/insert-new-interval/question

"""
QUESTION

intervals is a list of [start, end] pairs that don't overlap, sorted by start.
Add newInterval, merging any intervals that now overlap, and return the list
still sorted and with no overlaps. Intervals that only touch, like [1, 2] and
[2, 3], count as overlapping.

Example 1:
    intervals = [[1, 3], [6, 9]]
    newInterval = [2, 5]
    Answer: [[1, 5], [6, 9]]

Example 2:
    intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]
    newInterval = [4, 8]
    Answer: [[1, 2], [3, 10], [12, 16]]

Example 3:
    intervals = []
    newInterval = [5, 7]
    Answer: [[5, 7]]

Limits:
    0 <= len(intervals) <= 10,000
    0 <= start <= end <= 100,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]),
    ([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8], [[1, 2], [3, 10], [12, 16]]),
    ([], [5, 7], [[5, 7]]),
    ([[1, 5]], [6, 8], [[1, 5], [6, 8]]),
]


def call(intervals, newInterval):
    return Solution().insert(intervals, newInterval)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def insert(
#         self, intervals: List[List[int]], newInterval: List[int]
#     ) -> List[List[int]]:
#         res = []
#
#         for i in range(len(intervals)):
#             if newInterval[1] < intervals[i][0]:
#                 res.append(newInterval)
#                 return res + intervals[i:]
#             elif newInterval[0] > intervals[i][1]:
#                 res.append(intervals[i])
#             else:
#                 newInterval = [
#                     min(newInterval[0], intervals[i][0]),
#                     max(newInterval[1], intervals[i][1]),
#                 ]
#         res.append(newInterval)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
