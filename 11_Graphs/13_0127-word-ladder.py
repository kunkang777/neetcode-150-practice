# 127. Word Ladder (Hard)
# https://leetcode.com/problems/word-ladder/
# https://neetcode.io/problems/word-ladder/question

"""
QUESTION

Change beginWord into endWord one letter at a time. Every word you make along
the way, including endWord, must be in wordList. beginWord doesn't have to be.
Return the number of words in the shortest such chain, counting both beginWord
and endWord, or 0 if it can't be done.

Example 1:
    beginWord = 'hit'
    endWord = 'cog'
    wordList = ['hot', 'dot', 'dog', 'lot', 'log', 'cog']
    Answer: 5

Example 2:
    beginWord = 'hit'
    endWord = 'cog'
    wordList = ['hot', 'dot', 'dog', 'lot', 'log']
    Answer: 0

Example 3:
    beginWord = 'a'
    endWord = 'c'
    wordList = ['a', 'b', 'c']
    Answer: 2

Limits:
    1 <= len(beginWord) <= 10
    1 <= len(wordList) <= 100
    All words have the same length and use lowercase letters
    beginWord and endWord are different
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog'], 5),
    ('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log'], 0),
    ('a', 'c', ['a', 'b', 'c'], 2),
]


def call(beginWord, endWord, wordList):
    return Solution().ladderLength(beginWord, endWord, wordList)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
#         if endWord not in wordList:
#             return 0
#
#         nei = collections.defaultdict(list)
#         wordList.append(beginWord)
#         for word in wordList:
#             for j in range(len(word)):
#                 pattern = word[:j] + "*" + word[j + 1 :]
#                 nei[pattern].append(word)
#
#         visit = set([beginWord])
#         q = deque([beginWord])
#         res = 1
#         while q:
#             for i in range(len(q)):
#                 word = q.popleft()
#                 if word == endWord:
#                     return res
#                 for j in range(len(word)):
#                     pattern = word[:j] + "*" + word[j + 1 :]
#                     for neiWord in nei[pattern]:
#                         if neiWord not in visit:
#                             visit.add(neiWord)
#                             q.append(neiWord)
#             res += 1
#         return 0
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
