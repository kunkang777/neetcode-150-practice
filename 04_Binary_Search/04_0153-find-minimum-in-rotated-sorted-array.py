# 153. Find Minimum in Rotated Sorted Array (Medium)
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
# https://neetcode.io/problems/find-minimum-in-rotated-sorted-array/question

"""
QUESTION

nums was sorted from smallest to largest, then possibly rotated: some number of
items were moved from the end to the front, keeping their order. All values are
different. Return the smallest one. Your answer must run in O(log n) time.

Example 1:
    nums = [3, 4, 5, 1, 2]
    Answer: 1

Example 2:
    nums = [4, 5, 6, 7, 0, 1, 2]
    Answer: 0

Example 3:
    nums = [11, 13, 15, 17]
    Answer: 11

Limits:
    1 <= len(nums) <= 1000
    -1000 <= nums[i] <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findMin(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 4, 5, 1, 2], 1),
    ([4, 5, 6, 7, 0, 1, 2], 0),
    ([11, 13, 15, 17], 11),
    ([1], 1),
    ([2, 1], 1),
]


def call(nums):
    return Solution().findMin(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def findMin(self, nums: List[int]) -> int:
#         start , end = 0, len(nums) - 1 
#         curr_min = float("inf")
#
#         while start  <  end :
#             mid = start + (end - start ) // 2
#             curr_min = min(curr_min,nums[mid])
#
#             # right has the min 
#             if nums[mid] > nums[end]:
#                 start = mid + 1
#
#             # left has the  min 
#             else:
#                 end = mid - 1 
#
#         return min(curr_min,nums[start])
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
