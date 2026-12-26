# 73. Set Matrix Zeroes (Medium)
# https://leetcode.com/problems/set-matrix-zeroes/
# https://neetcode.io/problems/set-zeroes-in-matrix/question

"""
QUESTION

Wherever the grid has a 0, set that cell's whole row and column to 0. Only zeros
that were there at the start count. Change the grid in place and return nothing.

Extra challenge: use only O(1) extra space.

Example 1:
    matrix = [
        [1, 1, 1],
        [1, 0, 1],
        [1, 1, 1],
    ]
    Afterwards: [
        [1, 0, 1],
        [0, 0, 0],
        [1, 0, 1],
    ]

Example 2:
    matrix = [
        [0, 1, 2, 0],
        [3, 4, 5, 2],
        [1, 3, 1, 5],
    ]
    Afterwards: [
        [0, 0, 0, 0],
        [0, 4, 5, 0],
        [0, 3, 1, 0],
    ]

Example 3:
    matrix = [[1]]
    Afterwards: [[1]]

Limits:
    1 <= rows, columns <= 200
    -2^31 <= matrix[i][j] <= 2^31 - 1
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
    ([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]], [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]),
    ([[1]], [[1]]),
]


def call(matrix):
    Solution().setZeroes(matrix)
    return matrix



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def setZeroes(self, matrix: List[List[int]]) -> None:
#         # O(1)
#         ROWS, COLS = len(matrix), len(matrix[0])
#         rowZero = False
#
#         # determine which rows/cols need to be zero
#         for r in range(ROWS):
#             for c in range(COLS):
#                 if matrix[r][c] == 0:
#                     matrix[0][c] = 0
#                     if r > 0:
#                         matrix[r][0] = 0
#                     else:
#                         rowZero = True
#
#         for r in range(1, ROWS):
#             for c in range(1, COLS):
#                 if matrix[0][c] == 0 or matrix[r][0] == 0:
#                     matrix[r][c] = 0
#
#         if matrix[0][0] == 0:
#             for r in range(ROWS):
#                 matrix[r][0] = 0
#
#         if rowZero:
#             for c in range(COLS):
#                 matrix[0][c] = 0
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
