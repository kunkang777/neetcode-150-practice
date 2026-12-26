# 90. Subsets II (Medium)
# https://leetcode.com/problems/subsets-ii/
# https://neetcode.io/problems/subsets-ii/question

"""
QUESTION

nums may contain repeated numbers. Return every possible subset, including the
empty one, without listing the same subset twice. Order doesn't matter.

Example 1:
    nums = [1, 2, 2]
    Answer: [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]

Example 2:
    nums = [0]
    Answer: [[], [0]]

Limits:
    1 <= len(nums) <= 11
    -20 <= nums[i] <= 20
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 2], [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]),
    ([0], [[], [0]]),
]


def call(nums):
    return Solution().subsetsWithDup(nums)


def check(got, expected, *args):  # order does not matter
    return anyorder_nested(got) == anyorder_nested(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
#         res = []
#         nums.sort()
#
#         def backtrack(i, subset):
#             if i == len(nums):
#                 res.append(subset[::])
#                 return
#
#             # All subsets that include nums[i]
#             subset.append(nums[i])
#             backtrack(i + 1, subset)
#             subset.pop()
#             # All subsets that don't include nums[i]
#             while i + 1 < len(nums) and nums[i] == nums[i + 1]:
#                 i += 1
#             backtrack(i + 1, subset)
#
#         backtrack(0, [])
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
