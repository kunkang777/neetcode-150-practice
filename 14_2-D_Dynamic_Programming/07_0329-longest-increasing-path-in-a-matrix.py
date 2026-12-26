# 329. Longest Increasing Path in a Matrix (Hard)
# https://leetcode.com/problems/longest-increasing-path-in-a-matrix/
# https://neetcode.io/problems/longest-increasing-path-in-matrix/question

"""
QUESTION

Starting from any cell of a grid of numbers, keep moving up, down, left or right
to a cell with a strictly bigger number. Return the number of cells in the
longest path you can make.

Example 1:
    matrix = [
        [9, 9, 4],
        [6, 6, 8],
        [2, 1, 1],
    ]
    Answer: 4

Example 2:
    matrix = [
        [3, 4, 5],
        [3, 2, 6],
        [2, 2, 1],
    ]
    Answer: 4

Example 3:
    matrix = [[1]]
    Answer: 1

Limits:
    1 <= rows, columns <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[9, 9, 4], [6, 6, 8], [2, 1, 1]], 4),
    ([[3, 4, 5], [3, 2, 6], [2, 2, 1]], 4),
    ([[1]], 1),
]


def call(matrix):
    return Solution().longestIncreasingPath(matrix)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
#         ROWS, COLS = len(matrix), len(matrix[0])
#         dp = {}  # (r, c) -> LIP
#
#         def dfs(r, c, prevVal):
#             if r < 0 or r == ROWS or c < 0 or c == COLS or matrix[r][c] <= prevVal:
#                 return 0
#             if (r, c) in dp:
#                 return dp[(r, c)]
#
#             res = 1
#             res = max(res, 1 + dfs(r + 1, c, matrix[r][c]))
#             res = max(res, 1 + dfs(r - 1, c, matrix[r][c]))
#             res = max(res, 1 + dfs(r, c + 1, matrix[r][c]))
#             res = max(res, 1 + dfs(r, c - 1, matrix[r][c]))
#             dp[(r, c)] = res
#             return res
#
#         for r in range(ROWS):
#             for c in range(COLS):
#                 dfs(r, c, -1)
#         return max(dp.values())
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
