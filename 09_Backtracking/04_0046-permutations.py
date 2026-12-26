# 46. Permutations (Medium)
# https://leetcode.com/problems/permutations/
# https://neetcode.io/problems/permutations/question

"""
QUESTION

All the numbers in nums are different. Return every possible ordering of them.
The list of orderings can be in any order.

Example 1:
    nums = [1, 2, 3]
    Answer: [
        [1, 2, 3],
        [1, 3, 2],
        [2, 1, 3],
        [2, 3, 1],
        [3, 1, 2],
        [3, 2, 1],
    ]

Example 2:
    nums = [0, 1]
    Answer: [[0, 1], [1, 0]]

Example 3:
    nums = [1]
    Answer: [[1]]

Limits:
    1 <= len(nums) <= 6
    -10 <= nums[i] <= 10
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
    ([0, 1], [[0, 1], [1, 0]]),
    ([1], [[1]]),
]


def call(nums):
    return Solution().permute(nums)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def permute(self, nums: List[int]) -> List[List[int]]:
#         res = []
#
#         # base case
#         if len(nums) == 1:
#             return [nums[:]]  # nums[:] is a deep copy
#
#         for i in range(len(nums)):
#             n = nums.pop(0)
#             perms = self.permute(nums)
#
#             for perm in perms:
#                 perm.append(n)
#             res.extend(perms)
#             nums.append(n)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
