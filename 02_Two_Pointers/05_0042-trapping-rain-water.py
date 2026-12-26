# 42. Trapping Rain Water (Hard)
# https://leetcode.com/problems/trapping-rain-water/
# https://neetcode.io/problems/trapping-rain-water/question

"""
QUESTION

height describes a row of bars, each 1 unit wide. After it rains, water fills
the dips between taller bars. Return the total units of water trapped.

Example 1:
    height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    Answer: 6

Example 2:
    height = [4, 2, 0, 3, 2, 5]
    Answer: 9

Example 3:
    height = [1]
    Answer: 0

Limits:
    1 <= len(height) <= 20,000
    0 <= height[i] <= 100,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def trap(self, height: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
    ([4, 2, 0, 3, 2, 5], 9),
    ([1], 0),
    ([3, 0, 3], 3),
]


def call(height):
    return Solution().trap(height)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def trap(self, height: List[int]) -> int:
#         if not height:
#             return 0
#
#         l, r = 0, len(height) - 1
#         leftMax, rightMax = height[l], height[r]
#         res = 0
#         while l < r:
#             if leftMax < rightMax:
#                 l += 1
#                 leftMax = max(leftMax, height[l])
#                 res += leftMax - height[l]
#             else:
#                 r -= 1
#                 rightMax = max(rightMax, height[r])
#                 res += rightMax - height[r]
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
