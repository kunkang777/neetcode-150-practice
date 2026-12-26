# 1. Two Sum (Easy)
# https://leetcode.com/problems/two-sum/
# https://neetcode.io/problems/two-integer-sum/question

"""
QUESTION

Find the two numbers in nums that add up to target, and return their positions
(indexes) in the list.

You can't use the same position twice. There is always exactly one correct pair.
The tests here accept the two indexes in either order.

Example 1:
    nums = [2, 7, 11, 15]
    target = 9
    Answer: [0, 1]

Example 2:
    nums = [3, 2, 4]
    target = 6
    Answer: [1, 2]

Example 3:
    nums = [3, 3]
    target = 6
    Answer: [0, 1]

Limits:
    2 <= len(nums) <= 10,000
    -10,000,000 <= nums[i], target <= 10,000,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),
    ([3, 3], 6, [0, 1]),
    ([-1, -2, -3, -4], -7, [2, 3]),
]


def call(nums, target):
    return Solution().twoSum(nums, target)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         prevMap = {}  # val -> index
#
#         for i, n in enumerate(nums):
#             diff = target - n
#             if diff in prevMap:
#                 return [prevMap[diff], i]
#             prevMap[n] = i
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
