# 312. Burst Balloons (Hard)
# https://leetcode.com/problems/burst-balloons/
# https://neetcode.io/problems/burst-balloons/question

"""
QUESTION

nums is a row of balloons with numbers on them. Popping balloon i earns (number
on its left) x nums[i] x (number on its right), and then its neighbors become
next to each other. Past either end of the row, count the missing balloon as 1.
Return the most points you can earn by popping every balloon.

Example 1:
    nums = [3, 1, 5, 8]
    Answer: 167

Example 2:
    nums = [1, 5]
    Answer: 10

Example 3:
    nums = [5]
    Answer: 5

Limits:
    1 <= len(nums) <= 300
    0 <= nums[i] <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 1, 5, 8], 167),
    ([1, 5], 10),
    ([5], 5),
]


def call(nums):
    return Solution().maxCoins(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def maxCoins(self, nums: List[int]) -> int:
#         cache = {}
#         nums = [1] + nums + [1]
#
#         for offset in range(2, len(nums)):
#             for left in range(len(nums) - offset):
#                 right = left + offset
#                 for pivot in range(left + 1, right):
#                     coins = nums[left] * nums[pivot] * nums[right]
#                     coins += cache.get((left, pivot), 0) + cache.get((pivot, right), 0)
#                     cache[(left, right)] = max(coins, cache.get((left, right), 0))
#         return cache.get((0, len(nums) - 1), 0)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
