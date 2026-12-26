# 746. Min Cost Climbing Stairs (Easy)
# https://leetcode.com/problems/min-cost-climbing-stairs/
# https://neetcode.io/problems/min-cost-climbing-stairs/question

"""
QUESTION

cost[i] is what you pay to stand on step i. After paying, you can climb 1 or 2
steps. You can start on step 0 or step 1. The top is just past the last step.
Return the lowest total cost to reach it.

Example 1:
    cost = [10, 15, 20]
    Answer: 15

Example 2:
    cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]
    Answer: 6

Example 3:
    cost = [0, 0]
    Answer: 0

Limits:
    2 <= len(cost) <= 100
    0 <= cost[i] <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([10, 15, 20], 15),
    ([1, 100, 1, 1, 1, 100, 1, 1, 100, 1], 6),
    ([0, 0], 0),
]


def call(cost):
    return Solution().minCostClimbingStairs(cost)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def minCostClimbingStairs(self, cost: List[int]) -> int:
#         for i in range(len(cost) - 3, -1, -1):
#             cost[i] += min(cost[i + 1], cost[i + 2])
#
#         return min(cost[0], cost[1])
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
