# 150. Evaluate Reverse Polish Notation (Medium)
# https://leetcode.com/problems/evaluate-reverse-polish-notation/
# https://neetcode.io/problems/evaluate-reverse-polish-notation/question

"""
QUESTION

tokens is a math expression in Reverse Polish Notation, where each operator
comes after the two values it applies to (so 2 1 + means 2 + 1). Return the
result.

The operators are + - * and /. Division drops the decimal part, rounding toward
zero.

Example 1:
    tokens = ['2', '1', '+', '3', '*']
    Answer: 9

Example 2:
    tokens = ['4', '13', '5', '/', '+']
    Answer: 6

Example 3:
    tokens = ['10', '6', '9', '3', '+', '-11', '*', '/', '*', '17', '+', '5', '+']
    Answer: 22

Limits:
    1 <= len(tokens) <= 10,000
    Numbers are between -200 and 200
    No division by zero
    Every step fits in a 32-bit integer
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (['2', '1', '+', '3', '*'], 9),
    (['4', '13', '5', '/', '+'], 6),
    (['10', '6', '9', '3', '+', '-11', '*', '/', '*', '17', '+', '5', '+'], 22),
    (['18'], 18),
]


def call(tokens):
    return Solution().evalRPN(tokens)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def evalRPN(self, tokens: List[str]) -> int:
#         stack = []
#         for c in tokens:
#             if c == "+":
#                 stack.append(stack.pop() + stack.pop())
#             elif c == "-":
#                 a, b = stack.pop(), stack.pop()
#                 stack.append(b - a)
#             elif c == "*":
#                 stack.append(stack.pop() * stack.pop())
#             elif c == "/":
#                 a, b = stack.pop(), stack.pop()
#                 stack.append(int(float(b) / a))
#             else:
#                 stack.append(int(c))
#         return stack[0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
