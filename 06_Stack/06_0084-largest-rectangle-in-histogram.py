# 84. Largest Rectangle in Histogram (Hard)
# https://leetcode.com/problems/largest-rectangle-in-histogram/
# https://neetcode.io/problems/largest-rectangle-in-histogram/question

"""
QUESTION

heights describes a bar chart where every bar is 1 unit wide. Return the area of
the largest rectangle that fits completely inside the bars.

Example 1:
    heights = [2, 1, 5, 6, 2, 3]
    Answer: 10

Example 2:
    heights = [2, 4]
    Answer: 4

Example 3:
    heights = [1]
    Answer: 1

Limits:
    1 <= len(heights) <= 100,000
    0 <= heights[i] <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 1, 5, 6, 2, 3], 10),
    ([2, 4], 4),
    ([1], 1),
    ([2, 1, 2], 3),
]


def call(heights):
    return Solution().largestRectangleArea(heights)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def largestRectangleArea(self, heights: List[int]) -> int:
#         maxArea = 0
#         stack = []  # pair: (index, height)
#
#         for i, h in enumerate(heights):
#             start = i
#             while stack and stack[-1][1] > h:
#                 index, height = stack.pop()
#                 maxArea = max(maxArea, height * (i - index))
#                 start = index
#             stack.append((start, h))
#
#         for i, h in stack:
#             maxArea = max(maxArea, h * (len(heights) - i))
#         return maxArea
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
