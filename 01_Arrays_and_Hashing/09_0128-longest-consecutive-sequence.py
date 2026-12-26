# 128. Longest Consecutive Sequence (Medium)
# https://leetcode.com/problems/longest-consecutive-sequence/
# https://neetcode.io/problems/longest-consecutive-sequence/question

"""
QUESTION

Find the longest run of consecutive numbers (like 4, 5, 6, 7) that can be made
from the values in nums, and return its length. The numbers can be anywhere in
the list, in any order.

Your answer should run in O(n) time.

Example 1:
    nums = [100, 4, 200, 1, 3, 2]
    Answer: 4

Example 2:
    nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    Answer: 9

Example 3:
    nums = []
    Answer: 0

Limits:
    0 <= len(nums) <= 100,000
    -10^9 <= nums[i] <= 10^9
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([100, 4, 200, 1, 3, 2], 4),
    ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
    ([], 0),
    ([1, 2, 0, 1], 3),
]


def call(nums):
    return Solution().longestConsecutive(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def longestConsecutive(self, nums: List[int]) -> int:
#         numSet = set(nums)
#         longest = 0
#
#         for n in numSet:
#             # check if its the start of a sequence
#             if (n - 1) not in numSet:
#                 length = 1
#                 while (n + length) in numSet:
#                     length += 1
#                 longest = max(length, longest)
#         return longest
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
