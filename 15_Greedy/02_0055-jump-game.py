# 55. Jump Game (Medium)
# https://leetcode.com/problems/jump-game/
# https://neetcode.io/problems/jump-game/question

"""
QUESTION

You start at the first position of nums. nums[i] is the furthest you can jump
forward from position i. Return True if you can reach the last position,
otherwise False.

Example 1:
    nums = [2, 3, 1, 1, 4]
    Answer: True

Example 2:
    nums = [3, 2, 1, 0, 4]
    Answer: False

Example 3:
    nums = [0]
    Answer: True

Limits:
    1 <= len(nums) <= 1000
    0 <= nums[i] <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 3, 1, 1, 4], True),
    ([3, 2, 1, 0, 4], False),
    ([0], True),
    ([2, 0, 0], True),
]


def call(nums):
    return Solution().canJump(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def canJump(self, nums: List[int]) -> bool:
#         goal = len(nums) - 1
#
#         for i in range(len(nums) - 2, -1, -1):
#             if i + nums[i] >= goal:
#                 goal = i
#         return goal == 0
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
