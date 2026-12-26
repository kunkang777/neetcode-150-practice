# 212. Word Search II (Hard)
# https://leetcode.com/problems/word-search-ii/
# https://neetcode.io/problems/search-for-word-ii/question

"""
QUESTION

Given a grid of letters and a list of words, return the words that can be
spelled in the grid, in any order. To spell a word, move from cell to cell up,
down, left or right, without using the same cell twice in that word.

Example 1:
    board = [
        ['o', 'a', 'a', 'n'],
        ['e', 't', 'a', 'e'],
        ['i', 'h', 'k', 'r'],
        ['i', 'f', 'l', 'v'],
    ]
    words = ['oath', 'pea', 'eat', 'rain']
    Answer: ['eat', 'oath']

Example 2:
    board = [['a', 'b'], ['c', 'd']]
    words = ['abcb']
    Answer: []

Example 3:
    board = [['a']]
    words = ['a']
    Answer: ['a']

Limits:
    1 <= rows, columns <= 12
    1 <= len(words) <= 30,000
    1 <= len(words[i]) <= 10
    Lowercase English letters
    All words are different
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([['o', 'a', 'a', 'n'], ['e', 't', 'a', 'e'], ['i', 'h', 'k', 'r'], ['i', 'f', 'l', 'v']], ['oath', 'pea', 'eat', 'rain'], ['eat', 'oath']),
    ([['a', 'b'], ['c', 'd']], ['abcb'], []),
    ([['a']], ['a'], ['a']),
]


def call(board, words):
    return Solution().findWords(board, words)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class TrieNode:
#     def __init__(self):
#         self.children = {}
#         self.isWord = False
#         self.refs = 0
#
#     def addWord(self, word):
#         cur = self
#         cur.refs += 1
#         for c in word:
#             if c not in cur.children:
#                 cur.children[c] = TrieNode()
#             cur = cur.children[c]
#             cur.refs += 1
#         cur.isWord = True
#
#     def removeWord(self, word):
#         cur = self
#         cur.refs -= 1
#         for c in word:
#             if c in cur.children:
#                 cur = cur.children[c]
#                 cur.refs -= 1
#
#
# class Solution:
#     def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
#         root = TrieNode()
#         for w in words:
#             root.addWord(w)
#
#         ROWS, COLS = len(board), len(board[0])
#         res, visit = set(), set()
#
#         def dfs(r, c, node, word):
#             if (
#                 r not in range(ROWS) 
#                 or c not in range(COLS)
#                 or board[r][c] not in node.children
#                 or node.children[board[r][c]].refs < 1
#                 or (r, c) in visit
#             ):
#                 return
#
#             visit.add((r, c))
#             node = node.children[board[r][c]]
#             word += board[r][c]
#             if node.isWord:
#                 node.isWord = False
#                 res.add(word)
#                 root.removeWord(word)
#
#             dfs(r + 1, c, node, word)
#             dfs(r - 1, c, node, word)
#             dfs(r, c + 1, node, word)
#             dfs(r, c - 1, node, word)
#             visit.remove((r, c))
#
#         for r in range(ROWS):
#             for c in range(COLS):
#                 dfs(r, c, root, "")
#
#         return list(res)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
