# 79. Word Search (Medium)
# https://leetcode.com/problems/word-search/
# https://neetcode.io/problems/search-for-word/question

"""
QUESTION

Return True if word can be spelled in a grid of letters by moving from cell to
cell up, down, left or right, without using any cell twice. Otherwise return
False.

Example 1:
    board = [
        ['A', 'B', 'C', 'E'],
        ['S', 'F', 'C', 'S'],
        ['A', 'D', 'E', 'E'],
    ]
    word = 'ABCCED'
    Answer: True

Example 2:
    board = [
        ['A', 'B', 'C', 'E'],
        ['S', 'F', 'C', 'S'],
        ['A', 'D', 'E', 'E'],
    ]
    word = 'SEE'
    Answer: True

Example 3:
    board = [
        ['A', 'B', 'C', 'E'],
        ['S', 'F', 'C', 'S'],
        ['A', 'D', 'E', 'E'],
    ]
    word = 'ABCB'
    Answer: False

Limits:
    1 <= rows, columns <= 5
    1 <= len(word) <= 10
    Uppercase and lowercase English letters
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'ABCCED', True),
    ([['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'SEE', True),
    ([['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'ABCB', False),
    ([['a']], 'a', True),
]


def call(board, word):
    return Solution().exist(board, word)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def exist(self, board: List[List[str]], word: str) -> bool:
#         ROWS, COLS = len(board), len(board[0])
#         path = set()
#
#         def dfs(r, c, i):
#             if i == len(word):
#                 return True
#             if (
#                 min(r, c) < 0
#                 or r >= ROWS
#                 or c >= COLS
#                 or word[i] != board[r][c]
#                 or (r, c) in path
#             ):
#                 return False
#             path.add((r, c))
#             res = (
#                 dfs(r + 1, c, i + 1)
#                 or dfs(r - 1, c, i + 1)
#                 or dfs(r, c + 1, i + 1)
#                 or dfs(r, c - 1, i + 1)
#             )
#             path.remove((r, c))
#             return res
#
#         # To prevent TLE,reverse the word if frequency of the first letter is more than the last letter's
#         count = sum(map(Counter, board), Counter())
#         if count[word[0]] > count[word[-1]]:
#             word = word[::-1]
#
#         for r in range(ROWS):
#             for c in range(COLS):
#                 if dfs(r, c, 0):
#                     return True
#         return False
#
#     # O(n * m * 4^n)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
