# 5. Longest Palindromic Substring (Medium)
# https://leetcode.com/problems/longest-palindromic-substring/
# https://neetcode.io/problems/longest-palindromic-substring/question

"""
QUESTION

Return the longest stretch of s (characters next to each other) that is a
palindrome, meaning it reads the same both ways. If several are tied for
longest, return any of them.

Example 1:
    s = 'cbbd'
    Answer: 'bb'

Example 2:
    s = 'a'
    Answer: 'a'

Example 3:
    s = 'racecar'
    Answer: 'racecar'

Limits:
    1 <= len(s) <= 1000
    English letters and digits
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def longestPalindrome(self, s: str) -> str:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
# A number as the expected answer means: any palindrome of that length.
TESTS = [
    ('cbbd', 'bb'),
    ('a', 'a'),
    ('racecar', 'racecar'),
    ('babad', 3),
    ('forgeeksskeegfor', 'geeksskeeg'),
]


def call(s):
    return Solution().longestPalindrome(s)


def check(got, expected, s):
    size = expected if isinstance(expected, int) else len(expected)
    return isinstance(got, str) and got in s and got == got[::-1] and len(got) == size



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
#
# class Solution:
#     def longestPalindrome(self, s: str) -> str:
#         self.res = ""
#         self.lenres = 0
#         for i in range(len(s)):
#             s1 = self.helper(s, i, i)
#             s2 = self.helper(s, i, i + 1)
#         return s2
#
#     def helper(self, s, left, right):
#             while left >= 0 and right < len(s) and s[left] == s[right]:
#                 if (right - left + 1) > self.lenres:
#                     self.res = s[left:right+1]
#                     self.lenres = right - left + 1
#                 left -= 1
#                 right += 1
#             return self.res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
