# 115. Distinct Subsequences (Hard)
# https://leetcode.com/problems/distinct-subsequences/
# https://neetcode.io/problems/count-subsequences/question

"""
QUESTION

Return the number of different ways to get t by removing characters from s
without changing the order of the rest. Two ways are different if they keep
characters from different positions.

Example 1:
    s = 'rabbbit'
    t = 'rabbit'
    Answer: 3

Example 2:
    s = 'babgbag'
    t = 'bag'
    Answer: 5

Example 3:
    s = 'a'
    t = 'b'
    Answer: 0

Limits:
    1 <= len(s), len(t) <= 1000
    English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('rabbbit', 'rabbit', 3),
    ('babgbag', 'bag', 5),
    ('a', 'b', 0),
]


def call(s, t):
    return Solution().numDistinct(s, t)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def numDistinct(self, s: str, t: str) -> int:
#         cache = {}
#
#         for i in range(len(s) + 1):
#             cache[(i, len(t))] = 1
#         for j in range(len(t)):
#             cache[(len(s), j)] = 0
#
#         for i in range(len(s) - 1, -1, -1):
#             for j in range(len(t) - 1, -1, -1):
#                 if s[i] == t[j]:
#                     cache[(i, j)] = cache[(i + 1, j + 1)] + cache[(i + 1, j)]
#                 else:
#                     cache[(i, j)] = cache[(i + 1, j)]
#         return cache[(0, 0)]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
