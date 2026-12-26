# 48. Rotate Image (Medium)
# https://leetcode.com/problems/rotate-image/
# https://neetcode.io/problems/rotate-matrix/question

"""
QUESTION

Turn an n x n grid of numbers 90 degrees clockwise. Change the grid in place,
without building a second one, and return nothing.

Example 1:
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    Afterwards: [
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3],
    ]

Example 2:
    matrix = [
        [5, 1, 9, 11],
        [2, 4, 8, 10],
        [13, 3, 6, 7],
        [15, 14, 12, 16],
    ]
    Afterwards: [
        [15, 13, 2, 5],
        [14, 3, 4, 1],
        [12, 6, 8, 9],
        [16, 7, 10, 11],
    ]

Example 3:
    matrix = [[1]]
    Afterwards: [[1]]

Limits:
    1 <= n <= 20
    -1000 <= matrix[i][j] <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
    ([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]], [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]),
    ([[1]], [[1]]),
]


def call(matrix):
    Solution().rotate(matrix)
    return matrix



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def rotate(self, matrix: List[List[int]]) -> None:
#         """
#         Do not return anything, modify matrix in-place instead.
#         """
#         l, r = 0, len(matrix) - 1
#         while l < r:
#             for i in range(r - l):
#                 top, bottom = l, r
#
#                 # save the topleft
#                 topLeft = matrix[top][l + i]
#
#                 # move bottom left into top left
#                 matrix[top][l + i] = matrix[bottom - i][l]
#
#                 # move bottom right into bottom left
#                 matrix[bottom - i][l] = matrix[bottom][r - i]
#
#                 # move top right into bottom right
#                 matrix[bottom][r - i] = matrix[top + i][r]
#
#                 # move top left into top right
#                 matrix[top + i][r] = topLeft
#             r -= 1
#             l += 1
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
