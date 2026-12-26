# 51. N Queens (Hard)
# https://leetcode.com/problems/n-queens/
# https://neetcode.io/problems/n-queens/question

"""
QUESTION

Place n queens on an n x n chessboard so that no two attack each other: no two
share a row, a column or a diagonal. Return every possible board, in any order.
A board is a list of strings, one per row, with 'Q' for a queen and '.' for an
empty square.

Example 1:
    n = 4
    Answer: [
        ['.Q..', '...Q', 'Q...', '..Q.'],
        ['..Q.', 'Q...', '...Q', '.Q..'],
    ]

Example 2:
    n = 1
    Answer: [['Q']]

Example 3:
    n = 2
    Answer: []

Limits:
    1 <= n <= 8
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (4, [['.Q..', '...Q', 'Q...', '..Q.'], ['..Q.', 'Q...', '...Q', '.Q..']]),
    (1, [['Q']]),
    (2, []),
    (3, []),
]


def call(n):
    return Solution().solveNQueens(n)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def solveNQueens(self, n: int) -> List[List[str]]:
#         col = set()
#         posDiag = set()  # (r + c)
#         negDiag = set()  # (r - c)
#
#         res = []
#         board = [["."] * n for i in range(n)]
#
#         def backtrack(r):
#             if r == n:
#                 copy = ["".join(row) for row in board]
#                 res.append(copy)
#                 return
#
#             for c in range(n):
#                 if c in col or (r + c) in posDiag or (r - c) in negDiag:
#                     continue
#
#                 col.add(c)
#                 posDiag.add(r + c)
#                 negDiag.add(r - c)
#                 board[r][c] = "Q"
#
#                 backtrack(r + 1)
#
#                 col.remove(c)
#                 posDiag.remove(r + c)
#                 negDiag.remove(r - c)
#                 board[r][c] = "."
#
#         backtrack(0)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
