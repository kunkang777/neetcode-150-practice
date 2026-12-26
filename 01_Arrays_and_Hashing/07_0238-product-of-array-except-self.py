# 238. Product of Array Except Self (Medium)
# https://leetcode.com/problems/product-of-array-except-self/
# https://neetcode.io/problems/products-of-array-discluding-self/question

"""
QUESTION

Return a list where position i holds the product of every number in nums except
nums[i].

Extra challenge: do it in O(n) time without using division.

Example 1:
    nums = [1, 2, 3, 4]
    Answer: [24, 12, 8, 6]

Example 2:
    nums = [-1, 1, 0, -3, 3]
    Answer: [0, 0, 9, 0, 0]

Example 3:
    nums = [2, 3]
    Answer: [3, 2]

Limits:
    2 <= len(nums) <= 100,000
    -30 <= nums[i] <= 30
    The product before or after any position fits in a 32-bit integer
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 4], [24, 12, 8, 6]),
    ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
    ([2, 3], [3, 2]),
]


def call(nums):
    return Solution().productExceptSelf(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def productExceptSelf(self, nums: List[int]) -> List[int]:
#         res = [1] * (len(nums))
#
#         for i in range(1, len(nums)):
#             res[i] = res[i-1] * nums[i-1]
#         postfix = 1
#         for i in range(len(nums) - 1, -1, -1):
#             res[i] *= postfix
#             postfix *= nums[i]
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
