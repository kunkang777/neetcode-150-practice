# 22. Generate Parentheses (Medium)
# https://leetcode.com/problems/generate-parentheses/
# https://neetcode.io/problems/generate-parentheses/question

"""
QUESTION

Return every valid way to arrange n pairs of round brackets, in any order. Valid
means every bracket that opens is closed correctly.

Example 1:
    n = 1
    Answer: ['()']

Example 2:
    n = 2
    Answer: ['(())', '()()']

Example 3:
    n = 3
    Answer: ['((()))', '(()())', '(())()', '()(())', '()()()']

Limits:
    1 <= n <= 7
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (1, ['()']),
    (2, ['(())', '()()']),
    (3, ['((()))', '(()())', '(())()', '()(())', '()()()']),
]


def call(n):
    return Solution().generateParenthesis(n)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def generateParenthesis(self, n: int) -> List[str]:
#         stack = []
#         res = []
#
#         def backtrack(openN, closedN):
#             if openN == closedN == n:
#                 res.append("".join(stack))
#                 return
#
#             if openN < n:
#                 stack.append("(")
#                 backtrack(openN + 1, closedN)
#                 stack.pop()
#             if closedN < openN:
#                 stack.append(")")
#                 backtrack(openN, closedN + 1)
#                 stack.pop()
#
#         backtrack(0, 0)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
