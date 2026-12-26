# 136. Single Number (Easy)
# https://leetcode.com/problems/single-number/
# https://neetcode.io/problems/single-number/question

"""
QUESTION

Every number in nums appears exactly twice, except for one that appears once.
Return that one. Your answer must run in O(n) time and use only O(1) extra
space.

Example 1:
    nums = [2, 2, 1]
    Answer: 1

Example 2:
    nums = [4, 1, 2, 1, 2]
    Answer: 4

Example 3:
    nums = [1]
    Answer: 1

Limits:
    1 <= len(nums) <= 30,000
    -30,000 <= nums[i] <= 30,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 2, 1], 1),
    ([4, 1, 2, 1, 2], 4),
    ([1], 1),
    ([-3, 7, 7], -3),
]


def call(nums):
    return Solution().singleNumber(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def singleNumber(self, nums: List[int]) -> int:
#         res = 0
#         for n in nums:
#             res = n ^ res
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
