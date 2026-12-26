# 54. Spiral Matrix (Medium)
# https://leetcode.com/problems/spiral-matrix/
# https://neetcode.io/problems/spiral-matrix/question

"""
QUESTION

Return all the numbers of a grid in spiral order: start at the top left, go
right, then down, then left, then up, and keep circling inward.

Example 1:
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    Answer: [1, 2, 3, 6, 9, 8, 7, 4, 5]

Example 2:
    matrix = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
    ]
    Answer: [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

Example 3:
    matrix = [[1]]
    Answer: [1]

Limits:
    1 <= rows, columns <= 10
    -100 <= matrix[i][j] <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 6, 9, 8, 7, 4, 5]),
    ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
    ([[1]], [1]),
    ([[1], [2]], [1, 2]),
]


def call(matrix):
    return Solution().spiralOrder(matrix)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
#         res = []
#         left, right = 0, len(matrix[0])
#         top, bottom = 0, len(matrix)
#
#         while left < right and top < bottom:
#             # get every i in the top row
#             for i in range(left, right):
#                 res.append(matrix[top][i])
#             top += 1
#             # get every i in the right col
#             for i in range(top, bottom):
#                 res.append(matrix[i][right - 1])
#             right -= 1
#             if not (left < right and top < bottom):
#                 break
#             # get every i in the bottom row
#             for i in range(right - 1, left - 1, -1):
#                 res.append(matrix[bottom - 1][i])
#             bottom -= 1
#             # get every i in the left col
#             for i in range(bottom - 1, top - 1, -1):
#                 res.append(matrix[i][left])
#             left += 1
#
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
