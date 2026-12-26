# 252. Meeting Rooms (Easy)
# https://leetcode.com/problems/meeting-rooms/
# https://neetcode.io/problems/meeting-schedule/question

"""
QUESTION

intervals is a list of meetings, each with a start and an end time. Return True
if one person could attend all of them without any two overlapping. Otherwise
return False. A meeting may start at the moment another one ends.

For a meeting i, you can write i.start and i.end, or i[0] and i[1].

Example 1:
    intervals = [[0, 30], [5, 10], [15, 20]]
    Answer: False

Example 2:
    intervals = [[7, 10], [2, 4]]
    Answer: True

Example 3:
    intervals = []
    Answer: True

Limits:
    0 <= len(intervals) <= 10,000
    0 <= start < end <= 1,000,000
"""

from __future__ import annotations

from _helpers import *


class Interval(list):
    """A [start, end] pair. Both styles work: i[0], i[1] (LeetCode) and i.start, i.end (NeetCode)."""
    start = property(lambda self: self[0])
    end = property(lambda self: self[1])


class Solution:
    def canAttendMeetings(self, intervals):
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[0, 30], [5, 10], [15, 20]], False),
    ([[7, 10], [2, 4]], True),
    ([], True),
]


def call(intervals):
    return Solution().canAttendMeetings([Interval(i) for i in intervals])



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     """
#     @param intervals: an array of meeting time intervals
#     @return: if a person could attend all meetings
#     """
#
#     def canAttendMeetings(self, intervals):
#         intervals.sort(key=lambda i: i[0])
#
#         for i in range(1, len(intervals)):
#             i1 = intervals[i - 1]
#             i2 = intervals[i]
#
#             if i1[1] > i2[0]:
#                 return False
#         return True
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
