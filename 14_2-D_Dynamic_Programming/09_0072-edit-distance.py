# 72. Edit Distance (Medium)
# https://leetcode.com/problems/edit-distance/
# https://neetcode.io/problems/edit-distance/question

"""
QUESTION

Return the fewest steps needed to turn word1 into word2. In one step you can
insert a character, delete a character, or replace one character with another.

Example 1:
    word1 = 'horse'
    word2 = 'ros'
    Answer: 3

Example 2:
    word1 = 'intention'
    word2 = 'execution'
    Answer: 5

Example 3:
    word1 = ''
    word2 = 'abc'
    Answer: 3

Limits:
    0 <= len(word1), len(word2) <= 100
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('horse', 'ros', 3),
    ('intention', 'execution', 5),
    ('', 'abc', 3),
    ('a', 'a', 0),
]


def call(word1, word2):
    return Solution().minDistance(word1, word2)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def minDistance(self, word1: str, word2: str) -> int:
#         dp = [[float("inf")] * (len(word2) + 1) for i in range(len(word1) + 1)]
#
#         for j in range(len(word2) + 1):
#             dp[len(word1)][j] = len(word2) - j
#         for i in range(len(word1) + 1):
#             dp[i][len(word2)] = len(word1) - i
#
#         for i in range(len(word1) - 1, -1, -1):
#             for j in range(len(word2) - 1, -1, -1):
#                 if word1[i] == word2[j]:
#                     dp[i][j] = dp[i + 1][j + 1]
#                 else:
#                     dp[i][j] = 1 + min(dp[i + 1][j], dp[i][j + 1], dp[i + 1][j + 1])
#         return dp[0][0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
