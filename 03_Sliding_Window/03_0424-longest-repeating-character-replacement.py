# 424. Longest Repeating Character Replacement (Medium)
# https://leetcode.com/problems/longest-repeating-character-replacement/
# https://neetcode.io/problems/longest-repeating-substring-with-replacement/question

"""
QUESTION

s is made of uppercase letters. You may change up to k of its characters to any
other uppercase letter. Return the length of the longest stretch of one repeated
letter you can create.

Example 1:
    s = 'ABAB'
    k = 2
    Answer: 4

Example 2:
    s = 'AABABBA'
    k = 1
    Answer: 4

Example 3:
    s = 'A'
    k = 0
    Answer: 1

Limits:
    1 <= len(s) <= 100,000
    0 <= k <= len(s)
    Uppercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('ABAB', 2, 4),
    ('AABABBA', 1, 4),
    ('A', 0, 1),
    ('ABCDE', 1, 2),
]


def call(s, k):
    return Solution().characterReplacement(s, k)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def characterReplacement(self, s: str, k: int) -> int:
#         count = {}
#
#         l = 0
#         maxf = 0
#         for r in range(len(s)):
#             count[s[r]] = 1 + count.get(s[r], 0)
#             maxf = max(maxf, count[s[r]])
#
#             if (r - l + 1) - maxf > k:
#                 count[s[l]] -= 1
#                 l += 1
#
#         return (r - l + 1)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
