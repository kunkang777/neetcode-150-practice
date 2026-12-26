# 678. Valid Parenthesis String (Medium)
# https://leetcode.com/problems/valid-parenthesis-string/
# https://neetcode.io/problems/valid-parenthesis-string/question

"""
QUESTION

s contains only (, ) and *. Each * can be treated as (, as ) or as nothing.
Return True if some choice makes all the brackets match up correctly. Otherwise
return False.

Example 1:
    s = '()'
    Answer: True

Example 2:
    s = '(*)'
    Answer: True

Example 3:
    s = '(*))'
    Answer: True

Limits:
    1 <= len(s) <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def checkValidString(self, s: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('()', True),
    ('(*)', True),
    ('(*))', True),
    (')(', False),
    ('((*', False),
]


def call(s):
    return Solution().checkValidString(s)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Dynamic Programming: O(n^2)
# class Solution:
#     def checkValidString(self, s: str) -> bool:
#         dp = {(len(s), 0): True}  # key=(i, leftCount) -> isValid
#
#         def dfs(i, left):
#             if i == len(s) or left < 0:
#                 return left == 0
#             if (i, left) in dp:
#                 return dp[(i, left)]
#
#             if s[i] == "(":
#                 dp[(i, left)] = dfs(i + 1, left + 1)
#             elif s[i] == ")":
#                 dp[(i, left)] = dfs(i + 1, left - 1)
#             else:
#                 dp[(i, left)] = (
#                     dfs(i + 1, left + 1) or dfs(i + 1, left - 1) or dfs(i + 1, left)
#                 )
#             return dp[(i, left)]
#
#         return dfs(0, 0)
#
#
# # Greedy: O(n)
# class Solution:
#     def checkValidString(self, s: str) -> bool:
#         leftMin, leftMax = 0, 0
#
#         for c in s:
#             if c == "(":
#                 leftMin, leftMax = leftMin + 1, leftMax + 1
#             elif c == ")":
#                 leftMin, leftMax = leftMin - 1, leftMax - 1
#             else:
#                 leftMin, leftMax = leftMin - 1, leftMax + 1
#             if leftMax < 0:
#                 return False
#             if leftMin < 0:  # required because -> s = ( * ) (
#                 leftMin = 0
#         return leftMin == 0
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
