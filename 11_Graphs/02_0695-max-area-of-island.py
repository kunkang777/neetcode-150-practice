# 695. Max Area of Island (Medium)
# https://leetcode.com/problems/max-area-of-island/
# https://neetcode.io/problems/max-area-of-island/question

"""
QUESTION

grid is a map where 1 is land and 0 is water. An island is a group of land cells
joined up, down, left or right (not diagonally). Return the number of cells in
the largest island, or 0 if there is no land.

Example 1:
    grid = [
        [0, 1, 1, 0],
        [0, 1, 0, 0],
        [0, 0, 0, 1],
        [1, 0, 1, 1],
    ]
    Answer: 3

Example 2:
    grid = [[1, 1], [1, 1]]
    Answer: 4

Example 3:
    grid = [[0, 0]]
    Answer: 0

Limits:
    1 <= rows, columns <= 50
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[0, 1, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1], [1, 0, 1, 1]], 3),
    ([[1, 1], [1, 1]], 4),
    ([[0, 0]], 0),
]


def call(grid):
    return Solution().maxAreaOfIsland(grid)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
#         ROWS, COLS = len(grid), len(grid[0])
#         visit = set()
#
#         def dfs(r, c):
#             if (
#                 r < 0
#                 or r == ROWS
#                 or c < 0
#                 or c == COLS
#                 or grid[r][c] == 0
#                 or (r, c) in visit
#             ):
#                 return 0
#             visit.add((r, c))
#             return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)
#
#         area = 0
#         for r in range(ROWS):
#             for c in range(COLS):
#                 area = max(area, dfs(r, c))
#         return area
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
