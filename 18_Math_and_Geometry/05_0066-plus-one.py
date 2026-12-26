# 66. Plus One (Easy)
# https://leetcode.com/problems/plus-one/
# https://neetcode.io/problems/plus-one/question

"""
QUESTION

digits holds the digits of a whole number, one per position, with the most
significant digit first. Add 1 to the number and return the new list of digits.
There are no leading zeros, except for the number 0 itself.

Example 1:
    digits = [1, 2, 3]
    Answer: [1, 2, 4]

Example 2:
    digits = [4, 3, 2, 1]
    Answer: [4, 3, 2, 2]

Example 3:
    digits = [9]
    Answer: [1, 0]

Limits:
    1 <= len(digits) <= 100
    0 <= digits[i] <= 9
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3], [1, 2, 4]),
    ([4, 3, 2, 1], [4, 3, 2, 2]),
    ([9], [1, 0]),
    ([9, 9, 9], [1, 0, 0, 0]),
]


def call(digits):
    return Solution().plusOne(digits)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def plusOne(self, digits: List[int]) -> List[int]:
#         one = 1
#         i = 0
#         digits = digits[::-1]
#
#         while one:
#             if i < len(digits):
#                 if digits[i] == 9:
#                     digits[i] = 0
#                 else:
#                     digits[i] += 1
#                     one = 0
#             else:
#                 digits.append(one)
#                 one = 0
#             i += 1
#         return digits[::-1]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
