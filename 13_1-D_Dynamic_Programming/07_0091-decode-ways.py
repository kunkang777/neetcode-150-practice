# 91. Decode Ways (Medium)
# https://leetcode.com/problems/decode-ways/
# https://neetcode.io/problems/decode-ways/question

"""
QUESTION

Letters are turned into numbers with A = 1, B = 2, up to Z = 26, and then
written together with no gaps. s is the result. Return how many different
messages it could stand for. A number can't start with 0, so "06" doesn't mean
F. If s can't be decoded at all, return 0.

Example 1:
    s = '12'
    Answer: 2

Example 2:
    s = '226'
    Answer: 3

Example 3:
    s = '06'
    Answer: 0

Limits:
    1 <= len(s) <= 100
    Digits only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def numDecodings(self, s: str) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('12', 2),
    ('226', 3),
    ('06', 0),
    ('10', 1),
    ('2101', 1),
    ('27', 1),
]


def call(s):
    return Solution().numDecodings(s)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def numDecodings(self, s: str) -> int:
#         # Memoization
#         dp = {len(s): 1}
#
#         def dfs(i):
#             if i in dp:
#                 return dp[i]
#             if s[i] == "0":
#                 return 0
#
#             res = dfs(i + 1)
#             if i + 1 < len(s) and (
#                 s[i] == "1" or s[i] == "2" and s[i + 1] in "0123456"
#             ):
#                 res += dfs(i + 2)
#             dp[i] = res
#             return res
#
#         return dfs(0)
#
#         # Dynamic Programming
#         dp = {len(s): 1}
#         for i in range(len(s) - 1, -1, -1):
#             if s[i] == "0":
#                 dp[i] = 0
#             else:
#                 dp[i] = dp[i + 1]
#
#             if i + 1 < len(s) and (
#                 s[i] == "1" or s[i] == "2" and s[i + 1] in "0123456"
#             ):
#                 dp[i] += dp[i + 2]
#         return dp[0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
