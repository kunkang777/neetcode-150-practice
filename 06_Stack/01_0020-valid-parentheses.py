# 20. Valid Parentheses (Easy)
# https://leetcode.com/problems/valid-parentheses/
# https://neetcode.io/problems/validate-parentheses/question

"""
QUESTION

s contains only the characters ( ) { } [ and ]. Return True if every bracket
that opens is closed by the same type of bracket and in the right order.
Otherwise return False.

Example 1:
    s = '()'
    Answer: True

Example 2:
    s = '()[]{}'
    Answer: True

Example 3:
    s = '(]'
    Answer: False

Limits:
    1 <= len(s) <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isValid(self, s: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('()', True),
    ('()[]{}', True),
    ('(]', False),
    ('([)]', False),
    ('{[]}', True),
    ('(', False),
    (']', False),
]


def call(s):
    return Solution().isValid(s)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def isValid(self, s: str) -> bool:
#         bracketMap = {")": "(", "]": "[", "}": "{"}
#         stack = []
#
#         for c in s:
#             if c not in bracketMap:
#                 stack.append(c)
#                 continue
#             if not stack or stack[-1] != bracketMap[c]:
#                 return False
#             stack.pop()
#
#         return not stack
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
