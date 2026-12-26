# 62. Unique Paths (Medium)
# https://leetcode.com/problems/unique-paths/
# https://neetcode.io/problems/count-paths/question

"""
QUESTION

A robot starts in the top-left cell of a grid with m rows and n columns. It can
only move right or down. Return the number of different paths to the
bottom-right cell.

Example 1:
    m = 3
    n = 7
    Answer: 28

Example 2:
    m = 3
    n = 2
    Answer: 3

Example 3:
    m = 1
    n = 1
    Answer: 1

Limits:
    1 <= m, n <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (3, 7, 28),
    (3, 2, 3),
    (1, 1, 1),
    (7, 3, 28),
]


def call(m, n):
    return Solution().uniquePaths(m, n)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def uniquePaths(self, m: int, n: int) -> int:
#         row = [1] * n
#
#         for i in range(m - 1):
#             newRow = [1] * n
#             for j in range(n - 2, -1, -1):
#                 newRow[j] = newRow[j + 1] + row[j]
#             row = newRow
#         return row[0]
#
#         # O(n * m) O(n)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
