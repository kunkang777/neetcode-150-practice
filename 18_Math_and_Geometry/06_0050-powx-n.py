# 50. Powx N (Medium)
# https://leetcode.com/problems/powx-n/
# https://neetcode.io/problems/pow-x-n/question

"""
QUESTION

Return x raised to the power n, without using a built-in power function or
operator. n can be negative.

Example 1:
    x = 2.0
    n = 10
    Answer: 1024.0

Example 2:
    x = 2.1
    n = 3
    Answer: 9.261

Example 3:
    x = 2.0
    n = -2
    Answer: 0.25

Limits:
    -100 < x < 100
    -2^31 <= n <= 2^31 - 1
    If x is 0, n is positive
    -10,000 <= the answer <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def myPow(self, x: float, n: int) -> float:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (2.0, 10, 1024.0),
    (2.1, 3, 9.261),
    (2.0, -2, 0.25),
    (1.0, 0, 1.0),
    (-2.0, 3, -8.0),
]


def call(x, n):
    return Solution().myPow(x, n)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def myPow(self, x: float, n: int) -> float:
#         def helper(x, n):
#             if x == 0:
#                 return 0
#             if n == 0:
#                 return 1
#
#             res = helper(x * x, n // 2)
#             return x * res if n % 2 else res
#
#         res = helper(x, abs(n))
#         return res if n >= 0 else 1 / res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
