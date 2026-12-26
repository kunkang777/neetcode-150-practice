# 33. Search in Rotated Sorted Array (Medium)
# https://leetcode.com/problems/search-in-rotated-sorted-array/
# https://neetcode.io/problems/find-target-in-rotated-sorted-array/question

"""
QUESTION

nums was sorted from smallest to largest, then possibly rotated: some number of
items were moved from the end to the front, keeping their order. All values are
different. Return the index of target, or -1 if it isn't there. Your answer must
run in O(log n) time.

Example 1:
    nums = [4, 5, 6, 7, 0, 1, 2]
    target = 0
    Answer: 4

Example 2:
    nums = [4, 5, 6, 7, 0, 1, 2]
    target = 3
    Answer: -1

Example 3:
    nums = [1]
    target = 0
    Answer: -1

Limits:
    1 <= len(nums) <= 1000
    -1000 <= nums[i], target <= 1000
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
    ([4, 5, 6, 7, 0, 1, 2], 0, 4),
    ([4, 5, 6, 7, 0, 1, 2], 3, -1),
    ([1], 0, -1),
    ([3, 1], 1, 1),
    ([5, 1, 3], 5, 0),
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
#             mid = (l + r) // 2
#             if target == nums[mid]:
#                 return mid
#
#             # left sorted portion
#             if nums[l] <= nums[mid]:
#                 if target > nums[mid] or target < nums[l]:
#                     l = mid + 1
#                 else:
#                     r = mid - 1
#             # right sorted portion
#             else:
#                 if target < nums[mid] or target > nums[r]:
#                     r = mid - 1
#                 else:
#                     l = mid + 1
#         return -1
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
