# 56. Merge Intervals (Medium)
# https://leetcode.com/problems/merge-intervals/
# https://neetcode.io/problems/merge-intervals/question

"""
QUESTION

intervals is a list of [start, end] pairs in any order. Merge all the ones that
overlap and return the result. Intervals that only touch, like [1, 4] and [4,
5], count as overlapping. The answer can be in any order.

Example 1:
    intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
    Answer: [[1, 6], [8, 10], [15, 18]]

Example 2:
    intervals = [[1, 4], [4, 5]]
    Answer: [[1, 5]]

Example 3:
    intervals = [[1, 4], [0, 4]]
    Answer: [[0, 4]]

Limits:
    1 <= len(intervals) <= 1000
    0 <= start <= end <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
    ([[1, 4], [4, 5]], [[1, 5]]),
    ([[1, 4], [0, 4]], [[0, 4]]),
    ([[1, 4], [2, 3]], [[1, 4]]),
]


def call(intervals):
    return Solution().merge(intervals)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def merge(self, intervals: List[List[int]]) -> List[List[int]]:
#         intervals.sort(key=lambda pair: pair[0])
#         output = [intervals[0]]
#
#         for start, end in intervals:
#             lastEnd = output[-1][1]
#
#             if start <= lastEnd:
#                 # merge
#                 output[-1][1] = max(lastEnd, end)
#             else:
#                 output.append([start, end])
#         return output
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
