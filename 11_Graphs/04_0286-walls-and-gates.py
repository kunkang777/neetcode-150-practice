# 286. Walls and Gates (Medium)
# https://leetcode.com/problems/walls-and-gates/
# https://neetcode.io/problems/islands-and-treasure/question
# On neetcode.io the function is called islandsAndTreasure.

"""
QUESTION

rooms is a grid with three kinds of cells:
- -1 is a wall that can't be crossed
- 0 is a gate
- 2147483647 is an empty room

Fill each empty room with the number of steps to its nearest gate, moving up,
down, left or right. Rooms that can't reach a gate stay 2147483647. Change the
grid in place and return nothing.

Example 1:
    rooms = [
        [2147483647, -1, 0, 2147483647],
        [2147483647, 2147483647, 2147483647, -1],
        [2147483647, -1, 2147483647, -1],
        [0, -1, 2147483647, 2147483647],
    ]
    Afterwards: [
        [3, -1, 0, 1],
        [2, 2, 1, -1],
        [1, -1, 2, -1],
        [0, -1, 3, 4],
    ]

Example 2:
    rooms = [[-1]]
    Afterwards: [[-1]]

Example 3:
    rooms = [[0, 2147483647]]
    Afterwards: [[0, 1]]

Limits:
    1 <= rows, columns <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def wallsAndGates(self, rooms: List[List[int]]):
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[2147483647, -1, 0, 2147483647], [2147483647, 2147483647, 2147483647, -1], [2147483647, -1, 2147483647, -1], [0, -1, 2147483647, 2147483647]], [[3, -1, 0, 1], [2, 2, 1, -1], [1, -1, 2, -1], [0, -1, 3, 4]]),
    ([[-1]], [[-1]]),
    ([[0, 2147483647]], [[0, 1]]),
    ([[2147483647]], [[2147483647]]),
]


def call(rooms):
    Solution().wallsAndGates(rooms)
    return rooms



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     """
#     @param rooms: m x n 2D grid
#     @return: nothing
#     """
#
#     def wallsAndGates(self, rooms: List[List[int]]):
#         ROWS, COLS = len(rooms), len(rooms[0])
#         visit = set()
#         q = deque()
#
#         def addRooms(r, c):
#             if (
#                 min(r, c) < 0
#                 or r == ROWS
#                 or c == COLS
#                 or (r, c) in visit
#                 or rooms[r][c] == -1
#             ):
#                 return
#             visit.add((r, c))
#             q.append([r, c])
#
#         for r in range(ROWS):
#             for c in range(COLS):
#                 if rooms[r][c] == 0:
#                     q.append([r, c])
#                     visit.add((r, c))
#
#         dist = 0
#         while q:
#             for i in range(len(q)):
#                 r, c = q.popleft()
#                 rooms[r][c] = dist
#                 addRooms(r + 1, c)
#                 addRooms(r - 1, c)
#                 addRooms(r, c + 1)
#                 addRooms(r, c - 1)
#             dist += 1
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
