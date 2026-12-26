# 190. Reverse Bits (Easy)
# https://leetcode.com/problems/reverse-bits/
# https://neetcode.io/problems/reverse-bits/question

"""
QUESTION

Write n as exactly 32 binary digits, reverse the order of those digits, and
return the number you get.

Example 1:
    n = 43261596
    Answer: 964176192

Example 2:
    n = 4294967293
    Answer: 3221225471

Example 3:
    n = 0
    Answer: 0

Limits:
    n is not negative and fits in 32 bits
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def reverseBits(self, n: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (43261596, 964176192),
    (4294967293, 3221225471),
    (0, 0),
    (1, 2147483648),
]


def call(n):
    return Solution().reverseBits(n)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def reverseBits(self, n: int) -> int:
#         res = 0
#         for i in range(32):
#             bit = (n >> i) & 1
#             res += (bit << (31 - i))
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
