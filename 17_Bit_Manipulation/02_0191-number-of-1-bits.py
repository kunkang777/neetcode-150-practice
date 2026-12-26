# 191. Number of 1 Bits (Easy)
# https://leetcode.com/problems/number-of-1-bits/
# https://neetcode.io/problems/number-of-one-bits/question

"""
QUESTION

Return how many 1s there are when n is written in binary.

Example 1:
    n = 11
    Answer: 3

Example 2:
    n = 128
    Answer: 1

Example 3:
    n = 4294967293
    Answer: 31

Limits:
    n is not negative and fits in 32 bits
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def hammingWeight(self, n: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (11, 3),
    (128, 1),
    (4294967293, 31),
    (0, 0),
]


def call(n):
    return Solution().hammingWeight(n)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def hammingWeight(self, n: int) -> int:
#         res = 0
#         while n:
#             n &= n - 1
#             res += 1
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
