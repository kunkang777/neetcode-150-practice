# 704. Binary Search (Easy)
# https://leetcode.com/problems/binary-search/
# https://neetcode.io/problems/binary-search/question

"""
QUESTION

nums is sorted from smallest to largest and has no repeats. Return the index of
target, or -1 if it isn't there. Your answer must run in O(log n) time.

Example 1:
    nums = [-1, 0, 3, 5, 9, 12]
    target = 9
    Answer: 4

Example 2:
    nums = [-1, 0, 3, 5, 9, 12]
    target = 2
    Answer: -1

Example 3:
    nums = [5]
    target = 5
    Answer: 0

Limits:
    1 <= len(nums) <= 10,000
    -10,000 < nums[i], target < 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([-1, 0, 3, 5, 9, 12], 9, 4),
    ([-1, 0, 3, 5, 9, 12], 2, -1),
    ([5], 5, 0),
]


def call(nums, target):
    return Solution().search(nums, target)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def search(self, nums: List[int], target: int) -> int:
#         l, r = 0, len(nums) - 1
#
#         while l <= r:
#             m = l + ((r - l) // 2)  # (l + r) // 2 can lead to overflow
#             if nums[m] > target:
#                 r = m - 1
#             elif nums[m] < target:
#                 l = m + 1
#             else:
#                 return m
#         return -1
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
