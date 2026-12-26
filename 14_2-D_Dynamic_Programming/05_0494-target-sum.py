# 494. Target Sum (Medium)
# https://leetcode.com/problems/target-sum/
# https://neetcode.io/problems/target-sum/question

"""
QUESTION

Put a + or a - in front of every number in nums, then add everything up. Return
the number of ways to choose the signs so that the result equals target.

Example 1:
    nums = [1, 1, 1, 1, 1]
    target = 3
    Answer: 5

Example 2:
    nums = [1]
    target = 1
    Answer: 1

Example 3:
    nums = [1]
    target = 2
    Answer: 0

Limits:
    1 <= len(nums) <= 20
    0 <= nums[i] <= 1000
    -1000 <= target <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 1, 1, 1, 1], 3, 5),
    ([1], 1, 1),
    ([1], 2, 0),
    ([0, 0], 0, 4),
]


def call(nums, target):
    return Solution().findTargetSumWays(nums, target)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def findTargetSumWays(self, nums: List[int], target: int) -> int:
#         dp = {}  # (index, total) -> # of ways
#
#         def backtrack(i, total):
#             if i == len(nums):
#                 return 1 if total == target else 0
#             if (i, total) in dp:
#                 return dp[(i, total)]
#
#             dp[(i, total)] = backtrack(i + 1, total + nums[i]) + backtrack(
#                 i + 1, total - nums[i]
#             )
#             return dp[(i, total)]
#
#         return backtrack(0, 0)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
