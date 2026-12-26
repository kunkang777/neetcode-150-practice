# 167. Two Sum II Input Array Is Sorted (Medium)
# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
# https://neetcode.io/problems/two-integer-sum-ii/question

"""
QUESTION

numbers is sorted from smallest to largest. Find the two numbers that add up to
target and return their positions, smaller position first. Positions start at 1
here, not 0.

There is always exactly one answer, and you can't use the same position twice.
Use only O(1) extra space.

Example 1:
    numbers = [2, 7, 11, 15]
    target = 9
    Answer: [1, 2]

Example 2:
    numbers = [2, 3, 4]
    target = 6
    Answer: [1, 3]

Example 3:
    numbers = [-1, 0]
    target = -1
    Answer: [1, 2]

Limits:
    2 <= len(numbers) <= 30,000
    -1000 <= numbers[i], target <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 7, 11, 15], 9, [1, 2]),
    ([2, 3, 4], 6, [1, 3]),
    ([-1, 0], -1, [1, 2]),
    ([1, 2, 3, 4, 4, 9], 8, [4, 5]),
]


def call(numbers, target):
    return Solution().twoSum(numbers, target)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def twoSum(self, numbers: List[int], target: int) -> List[int]:
#         l, r = 0, len(numbers) - 1
#
#         while l < r:
#             curSum = numbers[l] + numbers[r]
#
#             if curSum > target:
#                 r -= 1
#             elif curSum < target:
#                 l += 1
#             else:
#                 return [l + 1, r + 1]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
