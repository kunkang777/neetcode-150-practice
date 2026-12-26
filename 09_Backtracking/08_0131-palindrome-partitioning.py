# 131. Palindrome Partitioning (Medium)
# https://leetcode.com/problems/palindrome-partitioning/
# https://neetcode.io/problems/palindrome-partitioning/question

"""
QUESTION

Cut s into pieces so that every piece is a palindrome (reads the same both
ways). Return every way to do it, in any order. Each way is a list of the pieces
from left to right.

Example 1:
    s = 'aab'
    Answer: [['a', 'a', 'b'], ['aa', 'b']]

Example 2:
    s = 'a'
    Answer: [['a']]

Example 3:
    s = 'aba'
    Answer: [['a', 'b', 'a'], ['aba']]

Limits:
    1 <= len(s) <= 20
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('aab', [['a', 'a', 'b'], ['aa', 'b']]),
    ('a', [['a']]),
    ('aba', [['a', 'b', 'a'], ['aba']]),
]


def call(s):
    return Solution().partition(s)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def partition(self, s: str) -> List[List[str]]:
#         res, part = [], []
#
#         def dfs(i):
#             if i >= len(s):
#                 res.append(part.copy())
#                 return
#             for j in range(i, len(s)):
#                 if self.isPali(s, i, j):
#                     part.append(s[i : j + 1])
#                     dfs(j + 1)
#                     part.pop()
#
#         dfs(0)
#         return res
#
#     def isPali(self, s, l, r):
#         while l < r:
#             if s[l] != s[r]:
#                 return False
#             l, r = l + 1, r - 1
#         return True
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
