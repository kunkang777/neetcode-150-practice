# 417. Pacific Atlantic Water Flow (Medium)
# https://leetcode.com/problems/pacific-atlantic-water-flow/
# https://neetcode.io/problems/pacific-atlantic-water-flow/question

"""
QUESTION

heights[r][c] is the height of a cell on a rectangular island. The Pacific Ocean
touches the top and left edges, and the Atlantic Ocean touches the bottom and
right edges. Water flows from a cell to a neighbor (up, down, left or right)
that is the same height or lower, and from an edge cell into the ocean it
touches.

Return every cell [r, c] from which water can reach both oceans, in any order.

Example 1:
    heights = [
        [1, 2, 2, 3, 5],
        [3, 2, 3, 4, 4],
        [2, 4, 5, 3, 1],
        [6, 7, 1, 4, 5],
        [5, 1, 1, 2, 4],
    ]
    Answer: [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]

Example 2:
    heights = [[1]]
    Answer: [[0, 0]]

Limits:
    1 <= rows, columns <= 100
    0 <= heights[r][c] <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]], [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]),
    ([[1]], [[0, 0]]),
]


def call(heights):
    return Solution().pacificAtlantic(heights)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
#         ROWS, COLS = len(heights), len(heights[0])
#         pac, atl = set(), set()
#
#         def dfs(r, c, visit, prevHeight):
#             if (
#                 (r, c) in visit
#                 or r < 0
#                 or c < 0
#                 or r == ROWS
#                 or c == COLS
#                 or heights[r][c] < prevHeight
#             ):
#                 return
#             visit.add((r, c))
#             dfs(r + 1, c, visit, heights[r][c])
#             dfs(r - 1, c, visit, heights[r][c])
#             dfs(r, c + 1, visit, heights[r][c])
#             dfs(r, c - 1, visit, heights[r][c])
#
#         for c in range(COLS):
#             dfs(0, c, pac, heights[0][c])
#             dfs(ROWS - 1, c, atl, heights[ROWS - 1][c])
#
#         for r in range(ROWS):
#             dfs(r, 0, pac, heights[r][0])
#             dfs(r, COLS - 1, atl, heights[r][COLS - 1])
#
#         res = []
#         for r in range(ROWS):
#             for c in range(COLS):
#                 if (r, c) in pac and (r, c) in atl:
#                     res.append([r, c])
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
