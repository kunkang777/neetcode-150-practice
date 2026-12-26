# 74. Search a 2d Matrix (Medium)
# https://leetcode.com/problems/search-a-2d-matrix/
# https://neetcode.io/problems/search-2d-matrix/question

"""
QUESTION

matrix is a grid of integers where each row is sorted from left to right, and
the first number of each row is bigger than the last number of the row above.
Return True if target is in the grid, otherwise False.

Your answer must run in O(log(m * n)) time for m rows and n columns.

Example 1:
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    target = 3
    Answer: True

Example 2:
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    target = 13
    Answer: False

Example 3:
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    target = 60
    Answer: True

Limits:
    1 <= rows, columns <= 100
    -10,000 <= matrix[i][j], target <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3, True),
    ([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13, False),
    ([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 60, True),
    ([[1]], 2, False),
]


def call(matrix, target):
    return Solution().searchMatrix(matrix, target)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
#         ROWS, COLS = len(matrix), len(matrix[0])
#
#         top, bot = 0, ROWS - 1
#         while top <= bot:
#             row = (top + bot) // 2
#             if target > matrix[row][-1]:
#                 top = row + 1
#             elif target < matrix[row][0]:
#                 bot = row - 1
#             else:
#                 break
#
#         if not (top <= bot):
#             return False
#         row = (top + bot) // 2
#         l, r = 0, COLS - 1
#         while l <= r:
#             m = (l + r) // 2
#             if target > matrix[row][m]:
#                 l = m + 1
#             elif target < matrix[row][m]:
#                 r = m - 1
#             else:
#                 return True
#         return False
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
