# 130. Surrounded Regions (Medium)
# https://leetcode.com/problems/surrounded-regions/
# https://neetcode.io/problems/surrounded-regions/question

"""
QUESTION

board is a grid of 'X' and 'O'. A group of 'O' cells joined up, down, left or
right is surrounded if none of its cells is on the edge of the board. Turn every
surrounded group into 'X'. Change the board in place and return nothing.

Example 1:
    board = [
        ['X', 'X', 'X', 'X'],
        ['X', 'O', 'O', 'X'],
        ['X', 'X', 'O', 'X'],
        ['X', 'O', 'X', 'X'],
    ]
    Afterwards: [
        ['X', 'X', 'X', 'X'],
        ['X', 'X', 'X', 'X'],
        ['X', 'X', 'X', 'X'],
        ['X', 'O', 'X', 'X'],
    ]

Example 2:
    board = [['X']]
    Afterwards: [['X']]

Example 3:
    board = [['O', 'O'], ['O', 'O']]
    Afterwards: [['O', 'O'], ['O', 'O']]

Limits:
    1 <= rows, columns <= 200
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([['X', 'X', 'X', 'X'], ['X', 'O', 'O', 'X'], ['X', 'X', 'O', 'X'], ['X', 'O', 'X', 'X']], [['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'O', 'X', 'X']]),
    ([['X']], [['X']]),
    ([['O', 'O'], ['O', 'O']], [['O', 'O'], ['O', 'O']]),
]


def call(board):
    Solution().solve(board)
    return board



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def solve(self, board: List[List[str]]) -> None:
#         rows, cols = len(board), len(board[0])
#         flag = set()
#
#         def dfs(r, c):
#             if not(r in range(rows) and c in range(cols)) or board[r][c] != 'O' or (r, c) in flag:
#                 return
#             flag.add((r, c))
#             return (dfs(r + 1, c), dfs(r - 1, c), dfs(r, c + 1), dfs(r, c - 1))
#
#         # traverse through the board
#         for r in range(rows):
#             for c in range(cols):
#                 if( (r == 0 or c == 0 or r == rows - 1 or c == cols - 1) and board[r][c] == 'O'):
#                     dfs(r, c)
#
#         # set all of the 'X's to 'O's
#         for r in range(rows):
#             for c in range(cols):
#                 if board[r][c] == 'O' and (r, c) not in flag:
#                     board[r][c] = 'X'
#
#     '''
#     def solve(self, board: List[List[str]]) -> None:
#         ROWS, COLS = len(board), len(board[0])
#
#         def capture(r, c):
#             if r < 0 or c < 0 or r == ROWS or c == COLS or board[r][c] != "O":
#                 return
#             board[r][c] = "T"
#             capture(r + 1, c)
#             capture(r - 1, c)
#             capture(r, c + 1)
#             capture(r, c - 1)
#
#         # 1. (DFS) Capture unsurrounded regions (O -> T)
#         for r in range(ROWS):
#             for c in range(COLS):
#                 if board[r][c] == "O" and (r in [0, ROWS - 1] or c in [0, COLS - 1]):
#                     capture(r, c)
#
#         # 2. Capture surrounded regions (O -> X)
#         for r in range(ROWS):
#             for c in range(COLS):
#                 if board[r][c] == "O":
#                     board[r][c] = "X"
#
#         # 3. Uncapture unsurrounded regions (T -> O)
#         for r in range(ROWS):
#             for c in range(COLS):
#                 if board[r][c] == "T":
#                     board[r][c] = "O"
#     '''
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
