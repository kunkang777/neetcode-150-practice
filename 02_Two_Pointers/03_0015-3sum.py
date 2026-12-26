# 15. 3sum (Medium)
# https://leetcode.com/problems/3sum/
# https://neetcode.io/problems/three-integer-sum/question

"""
QUESTION

Find every set of three numbers in nums that adds up to 0. The three numbers
must come from three different positions. Don't list the same three values
twice. The order of the triplets, and inside each triplet, doesn't matter.

Example 1:
    nums = [-1, 0, 1, 2, -1, -4]
    Answer: [
        [-1, -1, 2],
        [-1, 0, 1],
    ]

Example 2:
    nums = [0, 1, 1]
    Answer: []

Example 3:
    nums = [0, 0, 0]
    Answer: [[0, 0, 0]]

Limits:
    3 <= len(nums) <= 3000
    -100,000 <= nums[i] <= 100,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
    ([0, 1, 1], []),
    ([0, 0, 0], [[0, 0, 0]]),
    ([-2, 0, 0, 2, 2], [[-2, 0, 2]]),
]


def call(nums):
    return Solution().threeSum(nums)


def check(got, expected, *args):  # order does not matter
    return anyorder_nested(got) == anyorder_nested(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def threeSum(self, nums: List[int]) -> List[List[int]]:
#         res = []
#         nums.sort()
#
#         for i, a in enumerate(nums):
#             # Skip positive integers
#             if a > 0:
#                 break
#
#             if i > 0 and a == nums[i - 1]:
#                 continue
#
#             l, r = i + 1, len(nums) - 1
#             while l < r:
#                 threeSum = a + nums[l] + nums[r]
#                 if threeSum > 0:
#                     r -= 1
#                 elif threeSum < 0:
#                     l += 1
#                 else:
#                     res.append([a, nums[l], nums[r]])
#                     l += 1
#                     r -= 1
#                     while nums[l] == nums[l - 1] and l < r:
#                         l += 1
#
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
