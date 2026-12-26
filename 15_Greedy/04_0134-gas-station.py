# 134. Gas Station (Medium)
# https://leetcode.com/problems/gas-station/
# https://neetcode.io/problems/gas-station/question

"""
QUESTION

Gas stations stand in a circle. Station i gives you gas[i], and driving on to
the next station uses cost[i]. You start with an empty tank at a station of your
choice. Return the station from which you can drive all the way around once, or
-1 if there isn't one. There is never more than one answer.

Example 1:
    gas = [1, 2, 3, 4, 5]
    cost = [3, 4, 5, 1, 2]
    Answer: 3

Example 2:
    gas = [2, 3, 4]
    cost = [3, 4, 3]
    Answer: -1

Example 3:
    gas = [5]
    cost = [4]
    Answer: 0

Limits:
    1 <= len(gas) = len(cost) <= 100,000
    0 <= gas[i], cost[i] <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 4, 5], [3, 4, 5, 1, 2], 3),
    ([2, 3, 4], [3, 4, 3], -1),
    ([5], [4], 0),
    ([5, 1, 2, 3, 4], [4, 4, 1, 5, 1], 4),
]


def call(gas, cost):
    return Solution().canCompleteCircuit(gas, cost)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
#         start, end = len(gas) - 1, 0
#         total = gas[start] - cost[start]
#
#         while start >= end:
#             while total < 0 and start >= end:
#                 start -= 1
#                 total += gas[start] - cost[start]
#             if start == end:
#                 return start
#             total += gas[end] - cost[end]
#             end += 1
#         return -1
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
