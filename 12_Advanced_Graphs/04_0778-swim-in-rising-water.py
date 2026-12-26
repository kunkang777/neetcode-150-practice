# 778. Swim in Rising Water (Hard)
# https://leetcode.com/problems/swim-in-rising-water/
# https://neetcode.io/problems/swim-in-rising-water/question

"""
QUESTION

grid is an n x n square where grid[r][c] is the height of the ground, and every
height is different. Rain makes the water level rise, so that at time t it is t
everywhere. You can swim between two neighboring cells (up, down, left or right)
once the water is at least as high as both. Swimming itself takes no time.

Return the earliest time you can get from the top-left cell to the bottom-right
cell.

Example 1:
    grid = [[0, 2], [1, 3]]
    Answer: 3

Example 2:
    grid = [
        [0, 1, 2, 3, 4],
        [24, 23, 22, 21, 5],
        [12, 13, 14, 15, 16],
        [11, 17, 18, 19, 20],
        [10, 9, 8, 7, 6],
    ]
    Answer: 16

Example 3:
    grid = [[0]]
    Answer: 0

Limits:
    1 <= n <= 50
    0 <= grid[r][c] < n * n
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[0, 2], [1, 3]], 3),
    ([[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]], 16),
    ([[0]], 0),
]


def call(grid):
    return Solution().swimInWater(grid)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def swimInWater(self, grid: List[List[int]]) -> int:
#         N = len(grid)
#         visit = set()
#         minH = [[grid[0][0], 0, 0]]  # (time/max-height, r, c)
#         directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
#
#         visit.add((0, 0))
#         while minH:
#             t, r, c = heapq.heappop(minH)
#             if r == N - 1 and c == N - 1:
#                 return t
#             for dr, dc in directions:
#                 neiR, neiC = r + dr, c + dc
#                 if (
#                     neiR < 0
#                     or neiC < 0
#                     or neiR == N
#                     or neiC == N
#                     or (neiR, neiC) in visit
#                 ):
#                     continue
#                 visit.add((neiR, neiC))
#                 heapq.heappush(minH, [max(t, grid[neiR][neiC]), neiR, neiC])
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
