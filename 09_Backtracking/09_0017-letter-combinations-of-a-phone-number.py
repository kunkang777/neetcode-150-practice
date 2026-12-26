# 17. Letter Combinations of a Phone Number (Medium)
# https://leetcode.com/problems/letter-combinations-of-a-phone-number/
# https://neetcode.io/problems/combinations-of-a-phone-number/question

"""
QUESTION

digits contains digits from 2 to 9. On a phone keypad each digit stands for some
letters:
- 2 abc, 3 def, 4 ghi, 5 jkl
- 6 mno, 7 pqrs, 8 tuv, 9 wxyz

Return every string you can make by picking one letter for each digit, in any
order. If digits is empty, return an empty list.

Example 1:
    digits = '23'
    Answer: ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']

Example 2:
    digits = ''
    Answer: []

Example 3:
    digits = '2'
    Answer: ['a', 'b', 'c']

Limits:
    0 <= len(digits) <= 4
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('23', ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']),
    ('', []),
    ('2', ['a', 'b', 'c']),
    ('7', ['p', 'q', 'r', 's']),
]


def call(digits):
    return Solution().letterCombinations(digits)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def letterCombinations(self, digits: str) -> List[str]:
#         res = []
#         digitToChar = {
#             "2": "abc",
#             "3": "def",
#             "4": "ghi",
#             "5": "jkl",
#             "6": "mno",
#             "7": "qprs",
#             "8": "tuv",
#             "9": "wxyz",
#         }
#
#         def backtrack(i, curStr):
#             if len(curStr) == len(digits):
#                 res.append(curStr)
#                 return
#             for c in digitToChar[digits[i]]:
#                 backtrack(i + 1, curStr + c)
#
#         if digits:
#             backtrack(0, "")
#
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
