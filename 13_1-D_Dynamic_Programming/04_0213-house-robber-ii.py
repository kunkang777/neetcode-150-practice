# 213. House Robber II (Medium)
# https://leetcode.com/problems/house-robber-ii/
# https://neetcode.io/problems/house-robber-ii/question

"""
QUESTION

nums[i] is the money in house i, and the houses stand in a circle, so the first
and last are next to each other. You can't rob two houses next to each other,
because that sets off the alarm. Return the most money you can take.

Example 1:
    nums = [2, 3, 2]
    Answer: 3

Example 2:
    nums = [1, 2, 3, 1]
    Answer: 4

Example 3:
    nums = [1, 2, 3]
    Answer: 3

Limits:
    1 <= len(nums) <= 100
    0 <= nums[i] <= 200
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def rob(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 3, 2], 3),
    ([1, 2, 3, 1], 4),
    ([1, 2, 3], 3),
    ([5], 5),
]


def call(nums):
    return Solution().rob(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def rob(self, nums: List[int]) -> int:
#         return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))
#
#     def helper(self, nums):
#         rob1, rob2 = 0, 0
#
#         for n in nums:
#             newRob = max(rob1 + n, rob2)
#             rob1 = rob2
#             rob2 = newRob
#         return rob2
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
