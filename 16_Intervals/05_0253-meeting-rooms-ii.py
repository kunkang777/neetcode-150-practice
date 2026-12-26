# 253. Meeting Rooms II (Medium)
# https://leetcode.com/problems/meeting-rooms-ii/
# https://neetcode.io/problems/meeting-schedule-ii/question

"""
QUESTION

intervals is a list of meetings, each with a start and an end time. Return the
fewest rooms needed to hold all of them. A meeting may start in a room at the
moment another one there ends.

For a meeting i, you can write i.start and i.end, or i[0] and i[1].

Example 1:
    intervals = [[0, 30], [5, 10], [15, 20]]
    Answer: 2

Example 2:
    intervals = [[7, 10], [2, 4]]
    Answer: 1

Example 3:
    intervals = [[1, 5], [5, 10]]
    Answer: 1

Limits:
    0 <= len(intervals) <= 100,000
    0 <= start < end <= 1,000,000
"""

from __future__ import annotations

from _helpers import *


class Interval(list):
    """A [start, end] pair. Both styles work: i[0], i[1] (LeetCode) and i.start, i.end (NeetCode)."""
    start = property(lambda self: self[0])
    end = property(lambda self: self[1])


class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[0, 30], [5, 10], [15, 20]], 2),
    ([[7, 10], [2, 4]], 1),
    ([[1, 5], [5, 10]], 1),
    ([[1, 10], [2, 9], [3, 8]], 3),
]


def call(intervals):
    return Solution().minMeetingRooms([Interval(i) for i in intervals])



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def minMeetingRooms(self, intervals: List[List[int]]) -> int:
#         time = []
#         for start, end in intervals:
#             time.append((start, 1))
#             time.append((end, -1))
#
#         time.sort(key=lambda x: (x[0], x[1]))
#
#         count = 0
#         max_count = 0
#         for t in time:
#             count += t[1]
#             max_count = max(max_count, count)
#         return max_count
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
