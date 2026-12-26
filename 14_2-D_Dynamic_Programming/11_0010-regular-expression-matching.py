# 10. Regular Expression Matching (Hard)
# https://leetcode.com/problems/regular-expression-matching/
# https://neetcode.io/problems/regular-expression-matching/question

"""
QUESTION

Return True if the pattern p matches the whole of s, otherwise False. In the
pattern:
- . matches any one character
- * means zero or more of the character just before it

Example 1:
    s = 'aa'
    p = 'a'
    Answer: False

Example 2:
    s = 'aa'
    p = 'a*'
    Answer: True

Example 3:
    s = 'ab'
    p = '.*'
    Answer: True

Limits:
    1 <= len(s), len(p) <= 20
    s has lowercase letters only
    p can also have . and *
    Every * has a valid character before it
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('aa', 'a', False),
    ('aa', 'a*', True),
    ('ab', '.*', True),
    ('aab', 'c*a*b', True),
    ('mississippi', 'mis*is*p*.', False),
]


def call(s, p):
    return Solution().isMatch(s, p)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # BOTTOM-UP Dynamic Programming
# class Solution:
#     def isMatch(self, s: str, p: str) -> bool:
#         cache = [[False] * (len(p) + 1) for i in range(len(s) + 1)]
#         cache[len(s)][len(p)] = True
#
#         for i in range(len(s), -1, -1):
#             for j in range(len(p) - 1, -1, -1):
#                 match = i < len(s) and (s[i] == p[j] or p[j] == ".")
#
#                 if (j + 1) < len(p) and p[j + 1] == "*":
#                     cache[i][j] = cache[i][j + 2]
#                     if match:
#                         cache[i][j] = cache[i + 1][j] or cache[i][j]
#                 elif match:
#                     cache[i][j] = cache[i + 1][j + 1]
#
#         return cache[0][0]
#
#
# # TOP DOWN MEMOIZATION
# class Solution:
#     def isMatch(self, s: str, p: str) -> bool:
#         cache = {}
#
#         def dfs(i, j):
#             if (i, j) in cache:
#                 return cache[(i, j)]
#             if i >= len(s) and j >= len(p):
#                 return True
#             if j >= len(p):
#                 return False
#
#             match = i < len(s) and (s[i] == p[j] or p[j] == ".")
#             if (j + 1) < len(p) and p[j + 1] == "*":
#                 cache[(i, j)] = dfs(i, j + 2) or (  # dont use *
#                     match and dfs(i + 1, j)
#                 )  # use *
#                 return cache[(i, j)]
#             if match:
#                 cache[(i, j)] = dfs(i + 1, j + 1)
#                 return cache[(i, j)]
#             cache[(i, j)] = False
#             return False
#
#         return dfs(0, 0)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
