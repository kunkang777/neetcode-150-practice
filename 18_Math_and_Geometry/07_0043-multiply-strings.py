# 43. Multiply Strings (Medium)
# https://leetcode.com/problems/multiply-strings/
# https://neetcode.io/problems/multiply-strings/question

"""
QUESTION

num1 and num2 are whole numbers written as strings. Multiply them and return the
answer as a string. Don't convert the inputs straight to integers or use a
big-number library.

Example 1:
    num1 = '2'
    num2 = '3'
    Answer: '6'

Example 2:
    num1 = '123'
    num2 = '456'
    Answer: '56088'

Example 3:
    num1 = '0'
    num2 = '999'
    Answer: '0'

Limits:
    1 <= len(num1), len(num2) <= 200
    Digits only, with no leading zeros except for "0" itself
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('2', '3', '6'),
    ('123', '456', '56088'),
    ('0', '999', '0'),
    ('999', '999', '998001'),
]


def call(num1, num2):
    return Solution().multiply(num1, num2)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def multiply(self, num1: str, num2: str) -> str:
#         if "0" in [num1, num2]:
#             return "0"
#
#         res = [0] * (len(num1) + len(num2))
#         num1, num2 = num1[::-1], num2[::-1]
#         for i1 in range(len(num1)):
#             for i2 in range(len(num2)):
#                 digit = int(num1[i1]) * int(num2[i2])
#                 res[i1 + i2] += digit
#                 res[i1 + i2 + 1] += res[i1 + i2] // 10
#                 res[i1 + i2] = res[i1 + i2] % 10
#
#         res, beg = res[::-1], 0
#         while beg < len(res) and res[beg] == 0:
#             beg += 1
#         res = map(str, res[beg:])
#         return "".join(res)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
