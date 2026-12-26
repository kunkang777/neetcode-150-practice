# 202. Happy Number (Easy)
# https://leetcode.com/problems/happy-number/
# https://neetcode.io/problems/non-cyclical-number/question

"""
QUESTION

Take n and replace it with the sum of the squares of its digits. Keep repeating
this. If you ever reach 1, the number is happy. If it goes round in a loop
without reaching 1, it isn't. Return True if n is happy, otherwise False.

Example 1:
    n = 19
    Answer: True

Example 2:
    n = 2
    Answer: False

Example 3:
    n = 1
    Answer: True

Limits:
    1 <= n <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isHappy(self, n: int) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (19, True),
    (2, False),
    (1, True),
    (7, True),
]


def call(n):
    return Solution().isHappy(n)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def isHappy(self, n: int) -> bool:
#         slow, fast = n, self.sumSquareDigits(n)
#
#         while slow != fast:
#             fast = self.sumSquareDigits(fast)
#             fast = self.sumSquareDigits(fast)
#             slow = self.sumSquareDigits(slow)
#
#         return True if fast == 1 else False
#
#     def sumSquareDigits(self, n):
#         output = 0
#         while n:
#             output += (n % 10) ** 2
#             n = n // 10
#         return output
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
