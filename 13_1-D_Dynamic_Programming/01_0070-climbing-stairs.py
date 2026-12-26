# 70. Climbing Stairs (Easy)
# https://leetcode.com/problems/climbing-stairs/
# https://neetcode.io/problems/climbing-stairs/question

"""
QUESTION

A staircase has n steps. You can climb 1 or 2 steps at a time. Return how many
different ways there are to reach the top.

Example 1:
    n = 2
    Answer: 2

Example 2:
    n = 3
    Answer: 3

Example 3:
    n = 1
    Answer: 1

Limits:
    1 <= n <= 45
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def climbStairs(self, n: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (2, 2),
    (3, 3),
    (1, 1),
    (5, 8),
    (10, 89),
]


def call(n):
    return Solution().climbStairs(n)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def climbStairs(self, n: int) -> int:
#         if n <= 3:
#             return n
#         n1, n2 = 2, 3
#
#         for i in range(4, n + 1):
#             temp = n1 + n2
#             n1 = n2
#             n2 = temp
#         return n2
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
