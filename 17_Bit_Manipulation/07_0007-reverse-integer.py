# 7. Reverse Integer (Medium)
# https://leetcode.com/problems/reverse-integer/
# https://neetcode.io/problems/reverse-integer/question

"""
QUESTION

Return x with its digits reversed, keeping its sign. If the result is outside
the range -2^31 to 2^31 - 1, return 0. Imagine that you can't store numbers
bigger than 32 bits.

Example 1:
    x = 123
    Answer: 321

Example 2:
    x = -123
    Answer: -321

Example 3:
    x = 120
    Answer: 21

Limits:
    -2^31 <= x <= 2^31 - 1
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def reverse(self, x: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (123, 321),
    (-123, -321),
    (120, 21),
    (0, 0),
    (1534236469, 0),
    (-2147483648, 0),
]


def call(x):
    return Solution().reverse(x)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def reverse(self, x: int) -> int:
#         # Integer.MAX_VALUE = 2147483647 (end with 7)
#         # Integer.MIN_VALUE = -2147483648 (end with -8 )
#
#         MIN = -2147483648  # -2^31,
#         MAX = 2147483647  #  2^31 - 1
#
#         res = 0
#         while x:
#             digit = int(math.fmod(x, 10))  # (python dumb) -1 %  10 = 9
#             x = int(x / 10)  # (python dumb) -1 // 10 = -1
#
#             if res > MAX // 10 or (res == MAX // 10 and digit > MAX % 10):
#                 return 0
#             if res < MIN // 10 or (res == MIN // 10 and digit < MIN % 10):
#                 return 0
#             res = (res * 10) + digit
#
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
