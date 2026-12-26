# 53. Maximum Subarray (Medium)
# https://leetcode.com/problems/maximum-subarray/
# https://neetcode.io/problems/maximum-subarray/question

"""
QUESTION

Pick a stretch of nums (numbers next to each other, at least one) with the
largest sum. Return that sum.

Example 1:
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    Answer: 6

Example 2:
    nums = [1]
    Answer: 1

Example 3:
    nums = [5, 4, -1, 7, 8]
    Answer: 23

Limits:
    1 <= len(nums) <= 100,000
    -10,000 <= nums[i] <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
    ([1], 1),
    ([5, 4, -1, 7, 8], 23),
    ([-3, -1, -2], -1),
]


def call(nums):
    return Solution().maxSubArray(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def maxSubArray(self, nums: List[int]) -> int:
#         res = nums[0]
#
#         total = 0
#         for n in nums:
#             total += n
#             res = max(res, total)
#             if total < 0:
#                 total = 0
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
