# 208. Implement Trie Prefix Tree (Medium)
# https://leetcode.com/problems/implement-trie-prefix-tree/
# https://neetcode.io/problems/implement-prefix-tree/question
# On neetcode.io the class is called PrefixTree.

"""
QUESTION

Build a trie (prefix tree), which stores words letter by letter:
- insert(word) adds a word.
- search(word) returns True if that exact word was added.
- startsWith(prefix) returns True if any added word begins with prefix.

Example:
    Trie()
    insert('apple')
    search('apple') -> True
    search('app') -> False
    startsWith('app') -> True
    insert('app')
    search('app') -> True

Limits:
    1 <= len(word), len(prefix) <= 1000
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Trie:
    def __init__(self):
        # write your answer here
        pass

    def insert(self, word: str) -> None:
        # write your answer here
        pass

    def search(self, word: str) -> bool:
        # write your answer here
        pass

    def startsWith(self, prefix: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
TESTS = [
    (['Trie', 'insert', 'search', 'search', 'startsWith', 'insert', 'search'], [[], ['apple'], ['apple'], ['app'], ['app'], ['app'], ['app']], [None, None, True, False, True, None, True]),
]


def call(operations, arguments):
    return run_operations(Trie, operations, arguments)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class TrieNode:
#     def __init__(self):
#         self.children = [None] * 26
#         self.end = False
#
#
# class Trie:
#     def __init__(self):
#         """
#         Initialize your data structure here.
#         """
#         self.root = TrieNode()
#
#     def insert(self, word: str) -> None:
#         """
#         Inserts a word into the trie.
#         """
#         curr = self.root
#         for c in word:
#             i = ord(c) - ord("a")
#             if curr.children[i] is None:
#                 curr.children[i] = TrieNode()
#             curr = curr.children[i]
#         curr.end = True
#
#     def search(self, word: str) -> bool:
#         """
#         Returns if the word is in the trie.
#         """
#         curr = self.root
#         for c in word:
#             i = ord(c) - ord("a")
#             if curr.children[i] is None:
#                 return False
#             curr = curr.children[i]
#         return curr.end
#
#     def startsWith(self, prefix: str) -> bool:
#         """
#         Returns if there is any word in the trie that starts with the given prefix.
#         """
#         curr = self.root
#         for c in prefix:
#             i = ord(c) - ord("a")
#             if curr.children[i] is None:
#                 return False
#             curr = curr.children[i]
#         return True
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
