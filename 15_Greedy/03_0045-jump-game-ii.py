# 45. Jump Game II (Medium)
# https://leetcode.com/problems/jump-game-ii/
# https://neetcode.io/problems/jump-game-ii/question

"""
QUESTION

You start at the first position of nums. nums[i] is the furthest you can jump
forward from position i. Return the fewest jumps needed to reach the last
position. It can always be reached.

Example 1:
    nums = [2, 3, 1, 1, 4]
    Answer: 2

Example 2:
    nums = [2, 3, 0, 1, 4]
    Answer: 2

Example 3:
    nums = [0]
    Answer: 0

Limits:
    1 <= len(nums) <= 1000
    0 <= nums[i] <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def jump(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 3, 1, 1, 4], 2),
    ([2, 3, 0, 1, 4], 2),
    ([0], 0),
    ([1, 1, 1, 1], 3),
]


def call(nums):
    return Solution().jump(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def jump(self, nums: List[int]) -> int:
#         l, r = 0, 0
#         res = 0
#         while r < (len(nums) - 1):
#             maxJump = 0
#             for i in range(l, r + 1):
#                 maxJump = max(maxJump, i + nums[i])
#             l = r + 1
#             r = maxJump
#             res += 1
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
