# 287. Find the Duplicate Number (Medium)
# https://leetcode.com/problems/find-the-duplicate-number/
# https://neetcode.io/problems/find-duplicate-integer/question

"""
QUESTION

nums has n + 1 numbers, each between 1 and n. Exactly one value is repeated,
possibly more than twice. Return it.

Extra challenge: do it without changing nums and with only O(1) extra space.

Example 1:
    nums = [1, 3, 4, 2, 2]
    Answer: 2

Example 2:
    nums = [3, 1, 3, 4, 2]
    Answer: 3

Example 3:
    nums = [3, 3, 3, 3, 3]
    Answer: 3

Limits:
    1 <= n <= 10,000
    len(nums) = n + 1
    1 <= nums[i] <= n
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 3, 4, 2, 2], 2),
    ([3, 1, 3, 4, 2], 3),
    ([3, 3, 3, 3, 3], 3),
    ([1, 1], 1),
]


def call(nums):
    return Solution().findDuplicate(nums)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def findDuplicate(self, nums: List[int]) -> int:
#         slow, fast = 0, 0
#         while True:
#             slow = nums[slow]
#             fast = nums[nums[fast]]
#             if slow == fast:
#                 break
#
#         slow2 = 0
#         while True:
#             slow = nums[slow]
#             slow2 = nums[slow2]
#             if slow == slow2:
#                 return slow
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
