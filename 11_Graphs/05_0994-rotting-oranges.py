# 994. Rotting Oranges (Medium)
# https://leetcode.com/problems/rotting-oranges/
# https://neetcode.io/problems/rotting-fruit/question

"""
QUESTION

grid holds 0 (empty), 1 (fresh fruit) and 2 (rotten fruit). Every minute, any
fresh fruit directly above, below, left or right of a rotten one also goes
rotten. Return how many minutes pass until no fresh fruit is left, or -1 if some
fruit never rots.

Example 1:
    grid = [
        [2, 1, 1],
        [1, 1, 0],
        [0, 1, 1],
    ]
    Answer: 4

Example 2:
    grid = [
        [2, 1, 1],
        [0, 1, 1],
        [1, 0, 1],
    ]
    Answer: -1

Example 3:
    grid = [[0, 2]]
    Answer: 0

Limits:
    1 <= rows, columns <= 10
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4),
    ([[2, 1, 1], [0, 1, 1], [1, 0, 1]], -1),
    ([[0, 2]], 0),
]


def call(grid):
    return Solution().orangesRotting(grid)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def orangesRotting(self, grid: List[List[int]]) -> int:
#         q = collections.deque()
#         fresh = 0
#         time = 0
#
#         for r in range(len(grid)):
#             for c in range(len(grid[0])):
#                 if grid[r][c] == 1:
#                     fresh += 1
#                 if grid[r][c] == 2:
#                     q.append((r, c))
#
#         directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
#         while fresh > 0 and q:
#             length = len(q)
#             for i in range(length):
#                 r, c = q.popleft()
#
#                 for dr, dc in directions:
#                     row, col = r + dr, c + dc
#                     # if in bounds and nonrotten, make rotten
#                     # and add to q
#                     if (
#                         row in range(len(grid))
#                         and col in range(len(grid[0]))
#                         and grid[row][col] == 1
#                     ):
#                         grid[row][col] = 2
#                         q.append((row, col))
#                         fresh -= 1
#             time += 1
#         return time if fresh == 0 else -1
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
