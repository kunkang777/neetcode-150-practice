# 3. Longest Substring Without Repeating Characters (Medium)
# https://leetcode.com/problems/longest-substring-without-repeating-characters/
# https://neetcode.io/problems/longest-substring-without-duplicates/question

"""
QUESTION

Return the length of the longest stretch of s (characters next to each other) in
which no character repeats.

Example 1:
    s = 'abcabcbb'
    Answer: 3

Example 2:
    s = 'bbbbb'
    Answer: 1

Example 3:
    s = 'pwwkew'
    Answer: 3

Limits:
    0 <= len(s) <= 50,000
    Printable ASCII characters
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('abcabcbb', 3),
    ('bbbbb', 1),
    ('pwwkew', 3),
    ('', 0),
    ('abba', 2),
    (' ', 1),
]


def call(s):
    return Solution().lengthOfLongestSubstring(s)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def lengthOfLongestSubstring(self, s: str) -> int:
#         charSet = set()
#         l = 0
#         res = 0
#
#         for r in range(len(s)):
#             while s[r] in charSet:
#                 charSet.remove(s[l])
#                 l += 1
#             charSet.add(s[r])
#             res = max(res, r - l + 1)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
