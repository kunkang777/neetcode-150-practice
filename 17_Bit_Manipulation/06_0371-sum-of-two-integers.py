# 371. Sum of Two Integers (Medium)
# https://leetcode.com/problems/sum-of-two-integers/
# https://neetcode.io/problems/sum-of-two-integers/question

"""
QUESTION

Return the sum of a and b without using the + or - operators.

Python tip: its integers have no fixed size, so for negative numbers you need to
limit your work to 32 bits yourself.

Example 1:
    a = 1
    b = 2
    Answer: 3

Example 2:
    a = 2
    b = 3
    Answer: 5

Example 3:
    a = -1
    b = 1
    Answer: 0

Limits:
    -1000 <= a, b <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def getSum(self, a: int, b: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (1, 2, 3),
    (2, 3, 5),
    (-1, 1, 0),
    (-5, -7, -12),
]


def call(a, b):
    return Solution().getSum(a, b)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def getSum(self, a: int, b: int) -> int:
#         def add(a, b):
#             if not a or not b:
#                 return a or b
#             return add(a ^ b, (a & b) << 1)
#
#         if a * b < 0:  # assume a < 0, b > 0
#             if a > 0:
#                 return self.getSum(b, a)
#             if add(~a, 1) == b:  # -a == b
#                 return 0
#             if add(~a, 1) < b:  # -a < b
#                 return add(~add(add(~a, 1), add(~b, 1)), 1)  # -add(-a, -b)
#
#         return add(a, b)  # a*b >= 0 or (-a) > b > 0
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
