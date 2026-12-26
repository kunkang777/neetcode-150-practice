# 11. Container With Most Water (Medium)
# https://leetcode.com/problems/container-with-most-water/
# https://neetcode.io/problems/max-water-container/question

"""
QUESTION

height[i] is the height of a vertical line standing at position i. Pick two
lines to be the walls of a water container. The water level is set by the
shorter wall, and the width is the distance between the two positions. Return
the largest amount of water (width x shorter wall) any pair can hold.

Example 1:
    height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    Answer: 49

Example 2:
    height = [1, 1]
    Answer: 1

Example 3:
    height = [4, 3, 2, 1, 4]
    Answer: 16

Limits:
    2 <= len(height) <= 100,000
    0 <= height[i] <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def maxArea(self, height: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
    ([1, 1], 1),
    ([4, 3, 2, 1, 4], 16),
    ([1, 2, 1], 2),
]


def call(height):
    return Solution().maxArea(height)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def maxArea(self, height: List[int]) -> int:
#         l, r = 0, len(height) - 1
#         res = 0
#
#         while l < r:
#             res = max(res, min(height[l], height[r]) * (r - l))
#             if height[l] < height[r]:
#                 l += 1
#             elif height[r] <= height[l]:
#                 r -= 1
#
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
