# 1143. Longest Common Subsequence (Medium)
# https://leetcode.com/problems/longest-common-subsequence/
# https://neetcode.io/problems/longest-common-subsequence/question

"""
QUESTION

A subsequence is what is left after removing some characters (or none) from a
string without changing the order of the rest. Return the length of the longest
subsequence that text1 and text2 have in common, or 0 if they share nothing.

Example 1:
    text1 = 'abcde'
    text2 = 'ace'
    Answer: 3

Example 2:
    text1 = 'abc'
    text2 = 'abc'
    Answer: 3

Example 3:
    text1 = 'abc'
    text2 = 'def'
    Answer: 0

Limits:
    1 <= len(text1), len(text2) <= 1000
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('abcde', 'ace', 3),
    ('abc', 'abc', 3),
    ('abc', 'def', 0),
]


def call(text1, text2):
    return Solution().longestCommonSubsequence(text1, text2)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def longestCommonSubsequence(self, text1: str, text2: str) -> int:
#         dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]
#
#         for i in range(len(text1) - 1, -1, -1):
#             for j in range(len(text2) - 1, -1, -1):
#                 if text1[i] == text2[j]:
#                     dp[i][j] = 1 + dp[i + 1][j + 1]
#                 else:
#                     dp[i][j] = max(dp[i][j + 1], dp[i + 1][j])
#
#         return dp[0][0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
