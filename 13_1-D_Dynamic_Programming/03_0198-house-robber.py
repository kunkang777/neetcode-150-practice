# 198. House Robber (Medium)
# https://leetcode.com/problems/house-robber/
# https://neetcode.io/problems/house-robber/question

"""
QUESTION

nums[i] is the money in house i along a street. You can't rob two houses next to
each other, because that sets off the alarm. Return the most money you can take.

Example 1:
    nums = [1, 2, 3, 1]
    Answer: 4

Example 2:
    nums = [2, 7, 9, 3, 1]
    Answer: 12

Example 3:
    nums = [0]
    Answer: 0

Limits:
    1 <= len(nums) <= 100
    0 <= nums[i] <= 100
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
    ([1, 2, 3, 1], 4),
    ([2, 7, 9, 3, 1], 12),
    ([0], 0),
    ([2, 1, 1, 2], 4),
]


def call(nums):
    return Solution().rob(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def rob(self, nums: List[int]) -> int:
#         rob1, rob2 = 0, 0
#
#         for n in nums:
#             temp = max(n + rob1, rob2)
#             rob1 = rob2
#             rob2 = temp
#         return rob2
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
