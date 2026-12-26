# 211. Design Add and Search Words Data Structure (Medium)
# https://leetcode.com/problems/design-add-and-search-words-data-structure/
# https://neetcode.io/problems/design-word-search-data-structure/question

"""
QUESTION

Build a word dictionary:
- addWord(word) adds a word.
- search(word) returns True if a stored word matches it. A '.' in the search can
  stand for any one letter.

Example:
    WordDictionary()
    addWord('bad')
    addWord('dad')
    addWord('mad')
    search('pad') -> False
    search('bad') -> True
    search('.ad') -> True
    search('b..') -> True

Limits:
    1 <= len(word) <= 25
    Lowercase English letters, plus '.' in searches
    At most 2 dots per search
    At most 10,000 calls
"""

from __future__ import annotations

from _helpers import *


class WordDictionary:
    def __init__(self):
        # write your answer here
        pass

    def addWord(self, word: str) -> None:
        # write your answer here
        pass

    def search(self, word: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
TESTS = [
    (['WordDictionary', 'addWord', 'addWord', 'addWord', 'search', 'search', 'search', 'search'], [[], ['bad'], ['dad'], ['mad'], ['pad'], ['bad'], ['.ad'], ['b..']], [None, None, None, None, False, True, True, True]),
]


def call(operations, arguments):
    return run_operations(WordDictionary, operations, arguments)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class TrieNode:
#     def __init__(self):
#         self.children = {}  # a : TrieNode
#         self.word = False
#
#
# class WordDictionary:
#     def __init__(self):
#         self.root = TrieNode()
#
#     def addWord(self, word: str) -> None:
#         cur = self.root
#         for c in word:
#             if c not in cur.children:
#                 cur.children[c] = TrieNode()
#             cur = cur.children[c]
#         cur.word = True
#
#     def search(self, word: str) -> bool:
#         def dfs(j, root):
#             cur = root
#
#             for i in range(j, len(word)):
#                 c = word[i]
#                 if c == ".":
#                     for child in cur.children.values():
#                         if dfs(i + 1, child):
#                             return True
#                     return False
#                 else:
#                     if c not in cur.children:
#                         return False
#                     cur = cur.children[c]
#             return cur.word
#
#         return dfs(0, self.root)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
