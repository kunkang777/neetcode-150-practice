# 268. Missing Number (Easy)
# https://leetcode.com/problems/missing-number/
# https://neetcode.io/problems/missing-number/question

"""
QUESTION

nums has n different numbers, all between 0 and n. That leaves exactly one
number in that range missing. Return it.

Extra challenge: use only O(1) extra space and O(n) time.

Example 1:
    nums = [3, 0, 1]
    Answer: 2

Example 2:
    nums = [0, 1]
    Answer: 2

Example 3:
    nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
    Answer: 8

Limits:
    1 <= n = len(nums) <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 0, 1], 2),
    ([0, 1], 2),
    ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
    ([0], 1),
]


def call(nums):
    return Solution().missingNumber(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def missingNumber(self, nums: List[int]) -> int:
#         res = len(nums)
#
#         for i in range(len(nums)):
#             res += i - nums[i]
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
