# 139. Word Break (Medium)
# https://leetcode.com/problems/word-break/
# https://neetcode.io/problems/word-break/question

"""
QUESTION

Return True if s can be split into pieces that are all in wordDict. You may use
the same word more than once, and you don't have to use every word. Otherwise
return False.

Example 1:
    s = 'leetcode'
    wordDict = ['leet', 'code']
    Answer: True

Example 2:
    s = 'applepenapple'
    wordDict = ['apple', 'pen']
    Answer: True

Example 3:
    s = 'catsandog'
    wordDict = ['cats', 'dog', 'sand', 'and', 'cat']
    Answer: False

Limits:
    1 <= len(s) <= 200
    1 <= len(wordDict) <= 100
    1 <= len(wordDict[i]) <= 20
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('leetcode', ['leet', 'code'], True),
    ('applepenapple', ['apple', 'pen'], True),
    ('catsandog', ['cats', 'dog', 'sand', 'and', 'cat'], False),
    ('a', ['a'], True),
]


def call(s, wordDict):
    return Solution().wordBreak(s, wordDict)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def wordBreak(self, s: str, wordDict: List[str]) -> bool:
#
#         dp = [False] * (len(s) + 1)
#         dp[len(s)] = True
#
#         for i in range(len(s) - 1, -1, -1):
#             for w in wordDict:
#                 if (i + len(w)) <= len(s) and s[i : i + len(w)] == w:
#                     dp[i] = dp[i + len(w)]
#                 if dp[i]:
#                     break
#
#         return dp[0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
