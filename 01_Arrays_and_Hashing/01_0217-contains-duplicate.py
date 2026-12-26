# 217. Contains Duplicate (Easy)
# https://leetcode.com/problems/contains-duplicate/
# https://neetcode.io/problems/duplicate-integer/question
# On neetcode.io the function is called hasDuplicate.

"""
QUESTION

You get a list of integers, nums. Return True if any number shows up at least
twice, and False if every number is different.

Example 1:
    nums = [1, 2, 3, 1]
    Answer: True

Example 2:
    nums = [1, 2, 3, 4]
    Answer: False

Example 3:
    nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
    Answer: True

Limits:
    0 <= len(nums) <= 100,000
    -10^9 <= nums[i] <= 10^9
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 1], True),
    ([1, 2, 3, 4], False),
    ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
    ([], False),
]


def call(nums):
    return Solution().containsDuplicate(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def containsDuplicate(self, nums: List[int]) -> bool:
#         hashset = set()
#
#         for n in nums:
#             if n in hashset:
#                 return True
#             hashset.add(n)
#         return False
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
