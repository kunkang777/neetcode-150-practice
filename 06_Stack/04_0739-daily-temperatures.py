# 739. Daily Temperatures (Medium)
# https://leetcode.com/problems/daily-temperatures/
# https://neetcode.io/problems/daily-temperatures/question

"""
QUESTION

temperatures[i] is the temperature on day i. Return a list where position i is
the number of days after day i until a warmer day comes. Use 0 if it never gets
warmer.

Example 1:
    temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
    Answer: [1, 1, 4, 2, 1, 1, 0, 0]

Example 2:
    temperatures = [30, 40, 50, 60]
    Answer: [1, 1, 1, 0]

Example 3:
    temperatures = [30, 60, 90]
    Answer: [1, 1, 0]

Limits:
    1 <= len(temperatures) <= 100,000
    1 <= temperatures[i] <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([73, 74, 75, 71, 69, 72, 76, 73], [1, 1, 4, 2, 1, 1, 0, 0]),
    ([30, 40, 50, 60], [1, 1, 1, 0]),
    ([30, 60, 90], [1, 1, 0]),
]


def call(temperatures):
    return Solution().dailyTemperatures(temperatures)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
#         res = [0] * len(temperatures)
#         stack = []  # pair: [temp, index]
#
#         for i, t in enumerate(temperatures):
#             while stack and t > stack[-1][0]:
#                 stackT, stackInd = stack.pop()
#                 res[stackInd] = i - stackInd
#             stack.append((t, i))
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
