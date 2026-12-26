# 416. Partition Equal Subset Sum (Medium)
# https://leetcode.com/problems/partition-equal-subset-sum/
# https://neetcode.io/problems/partition-equal-subset-sum/question

"""
QUESTION

Return True if nums can be divided into two groups with the same sum. Otherwise
return False.

Example 1:
    nums = [1, 5, 11, 5]
    Answer: True

Example 2:
    nums = [1, 2, 3, 5]
    Answer: False

Example 3:
    nums = [2]
    Answer: False

Limits:
    1 <= len(nums) <= 100
    1 <= nums[i] <= 50
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 5, 11, 5], True),
    ([1, 2, 3, 5], False),
    ([2], False),
    ([3, 3], True),
]


def call(nums):
    return Solution().canPartition(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def canPartition(self, nums: List[int]) -> bool:
#         if sum(nums) % 2:
#             return False
#
#         dp = set()
#         dp.add(0)
#         target = sum(nums) // 2
#
#         for i in range(len(nums) - 1, -1, -1):
#             nextDP = set()
#             for t in dp:
#                 if (t + nums[i]) == target:
#                     return True
#                 nextDP.add(t + nums[i])
#                 nextDP.add(t)
#             dp = nextDP
#         return False
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
