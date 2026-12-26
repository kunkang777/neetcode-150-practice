# 300. Longest Increasing Subsequence (Medium)
# https://leetcode.com/problems/longest-increasing-subsequence/
# https://neetcode.io/problems/longest-increasing-subsequence/question

"""
QUESTION

Remove any numbers you like from nums, without changing the order of the rest,
so that what remains goes strictly up. Return the largest number of items that
can remain.

Example 1:
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    Answer: 4

Example 2:
    nums = [0, 1, 0, 3, 2, 3]
    Answer: 4

Example 3:
    nums = [7, 7, 7, 7]
    Answer: 1

Limits:
    1 <= len(nums) <= 1000
    -1000 <= nums[i] <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([10, 9, 2, 5, 3, 7, 101, 18], 4),
    ([0, 1, 0, 3, 2, 3], 4),
    ([7, 7, 7, 7], 1),
    ([1], 1),
]


def call(nums):
    return Solution().lengthOfLIS(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def lengthOfLIS(self, nums: List[int]) -> int:
#         LIS = [1] * len(nums)
#
#         for i in range(len(nums) - 1, -1, -1):
#             for j in range(i + 1, len(nums)):
#                 if nums[i] < nums[j]:
#                     LIS[i] = max(LIS[i], 1 + LIS[j])
#         return max(LIS)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
