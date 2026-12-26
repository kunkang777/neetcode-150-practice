# 78. Subsets (Medium)
# https://leetcode.com/problems/subsets/
# https://neetcode.io/problems/subsets/question

"""
QUESTION

All the numbers in nums are different. Return every possible subset, including
the empty one, in any order and without repeats.

Example 1:
    nums = [1, 2, 3]
    Answer: [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]

Example 2:
    nums = [0]
    Answer: [[], [0]]

Limits:
    1 <= len(nums) <= 10
    -10 <= nums[i] <= 10
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3], [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]),
    ([0], [[], [0]]),
]


def call(nums):
    return Solution().subsets(nums)


def check(got, expected, *args):  # order does not matter
    return anyorder_nested(got) == anyorder_nested(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def subsets(self, nums: List[int]) -> List[List[int]]:
#         res = []
#
#         subset = []
#
#         def dfs(i):
#             if i >= len(nums):
#                 res.append(subset.copy())
#                 return
#             # decision to include nums[i]
#             subset.append(nums[i])
#             dfs(i + 1)
#             # decision NOT to include nums[i]
#             subset.pop()
#             dfs(i + 1)
#
#         dfs(0)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
