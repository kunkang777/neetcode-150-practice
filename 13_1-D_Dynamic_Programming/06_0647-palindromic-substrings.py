# 647. Palindromic Substrings (Medium)
# https://leetcode.com/problems/palindromic-substrings/
# https://neetcode.io/problems/palindromic-substrings/question

"""
QUESTION

Count the stretches of s (characters next to each other) that are palindromes,
meaning they read the same both ways. Every single letter counts, and the same
text at two different places counts twice.

Example 1:
    s = 'abc'
    Answer: 3

Example 2:
    s = 'aaa'
    Answer: 6

Example 3:
    s = 'a'
    Answer: 1

Limits:
    1 <= len(s) <= 1000
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def countSubstrings(self, s: str) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('abc', 3),
    ('aaa', 6),
    ('a', 1),
    ('abba', 6),
]


def call(s):
    return Solution().countSubstrings(s)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def countSubstrings(self, s: str) -> int:
#         res = 0
#
#         for i in range(len(s)):
#             res += self.countPali(s, i, i)
#             res += self.countPali(s, i, i + 1)
#         return res
#
#     def countPali(self, s, l, r):
#         res = 0
#         while l >= 0 and r < len(s) and s[l] == s[r]:
#             res += 1
#             l -= 1
#             r += 1
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
