# 152. Maximum Product Subarray (Medium)
# https://leetcode.com/problems/maximum-product-subarray/
# https://neetcode.io/problems/maximum-product-subarray/question

"""
QUESTION

Pick a stretch of nums (numbers next to each other, at least one) so that
multiplying them together gives the largest result. Return that product.

Example 1:
    nums = [2, 3, -2, 4]
    Answer: 6

Example 2:
    nums = [-2, 0, -1]
    Answer: 0

Example 3:
    nums = [-2, 3, -4]
    Answer: 24

Limits:
    1 <= len(nums) <= 20,000
    -10 <= nums[i] <= 10
    Every such product fits in a 32-bit integer
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 3, -2, 4], 6),
    ([-2, 0, -1], 0),
    ([-2, 3, -4], 24),
    ([-2], -2),
]


def call(nums):
    return Solution().maxProduct(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def maxProduct(self, nums: List[int]) -> int:
#         # O(n)/O(1) : Time/Memory
#         res = nums[0]
#         curMin, curMax = 1, 1
#
#         for n in nums:
#
#             tmp = curMax * n
#             curMax = max(n * curMax, n * curMin, n)
#             curMin = min(tmp, n * curMin, n)
#             res = max(res, curMax)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
