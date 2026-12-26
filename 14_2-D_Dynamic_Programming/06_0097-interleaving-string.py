# 97. Interleaving String (Medium)
# https://leetcode.com/problems/interleaving-string/
# https://neetcode.io/problems/interleaving-string/question

"""
QUESTION

Return True if s3 can be made by mixing s1 and s2 together, using every
character of both and keeping the characters of each in their original order.
Otherwise return False.

Example 1:
    s1 = 'aabcc'
    s2 = 'dbbca'
    s3 = 'aadbbcbcac'
    Answer: True

Example 2:
    s1 = 'aabcc'
    s2 = 'dbbca'
    s3 = 'aadbbbaccc'
    Answer: False

Example 3:
    s1 = ''
    s2 = ''
    s3 = ''
    Answer: True

Limits:
    0 <= len(s1), len(s2) <= 100
    0 <= len(s3) <= 200
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('aabcc', 'dbbca', 'aadbbcbcac', True),
    ('aabcc', 'dbbca', 'aadbbbaccc', False),
    ('', '', '', True),
    ('a', '', 'a', True),
]


def call(s1, s2, s3):
    return Solution().isInterleave(s1, s2, s3)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
#         if len(s1) + len(s2) != len(s3):
#             return False
#
#         dp = [[False] * (len(s2) + 1) for i in range(len(s1) + 1)]
#         dp[len(s1)][len(s2)] = True
#
#         for i in range(len(s1), -1, -1):
#             for j in range(len(s2), -1, -1):
#                 if i < len(s1) and s1[i] == s3[i + j] and dp[i + 1][j]:
#                     dp[i][j] = True
#                 if j < len(s2) and s2[j] == s3[i + j] and dp[i][j + 1]:
#                     dp[i][j] = True
#         return dp[0][0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
