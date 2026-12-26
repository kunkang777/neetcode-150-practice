# 200. Number of Islands (Medium)
# https://leetcode.com/problems/number-of-islands/
# https://neetcode.io/problems/count-number-of-islands/question

"""
QUESTION

grid is a map where '1' is land and '0' is water. An island is a group of land
cells joined up, down, left or right (not diagonally). Everything outside the
grid is water. Return the number of islands.

Example 1:
    grid = [
        ['1', '1', '1', '1', '0'],
        ['1', '1', '0', '1', '0'],
        ['1', '1', '0', '0', '0'],
        ['0', '0', '0', '0', '0'],
    ]
    Answer: 1

Example 2:
    grid = [
        ['1', '1', '0', '0', '0'],
        ['1', '1', '0', '0', '0'],
        ['0', '0', '1', '0', '0'],
        ['0', '0', '0', '1', '1'],
    ]
    Answer: 3

Example 3:
    grid = [['0']]
    Answer: 0

Limits:
    1 <= rows, columns <= 100
    Cells are the strings '0' and '1'
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([['1', '1', '1', '1', '0'], ['1', '1', '0', '1', '0'], ['1', '1', '0', '0', '0'], ['0', '0', '0', '0', '0']], 1),
    ([['1', '1', '0', '0', '0'], ['1', '1', '0', '0', '0'], ['0', '0', '1', '0', '0'], ['0', '0', '0', '1', '1']], 3),
    ([['0']], 0),
]


def call(grid):
    return Solution().numIslands(grid)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:
#         if not grid or not grid[0]:
#             return 0
#
#         islands = 0
#         visit = set()
#         rows, cols = len(grid), len(grid[0])
#
#         def dfs(r, c):
#             if (
#                 r not in range(rows)
#                 or c not in range(cols)
#                 or grid[r][c] == "0"
#                 or (r, c) in visit
#             ):
#                 return
#
#             visit.add((r, c))
#             directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
#             for dr, dc in directions:
#                 dfs(r + dr, c + dc)
#
#         for r in range(rows):
#             for c in range(cols):
#                 if grid[r][c] == "1" and (r, c) not in visit:
#                     islands += 1
#                     dfs(r, c)
#         return islands
#
# # DFS O(1) Space and much less code
# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:
#         rows, cols = len(grid), len(grid[0])
#         def dfs(r, c):
#             if not 0 <= r < len(grid) or not 0 <= c < len(grid[0]) or grid[r][c] == '0':
#                 return 0
#             grid[r][c] = '0'
#             dfs(r + 1, c)
#             dfs(r - 1, c)
#             dfs(r, c + 1)
#             dfs(r, c - 1)
#             return 1
#         count = 0
#         for r in range(rows):
#             for c in range(cols):
#                 count += dfs(r, c)
#         return count
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
