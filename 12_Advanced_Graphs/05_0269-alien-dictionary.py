# 269. Alien Dictionary (Hard)
# https://leetcode.com/problems/alien-dictionary/
# https://neetcode.io/problems/foreign-dictionary/question
# On neetcode.io the function is called foreignDictionary.

"""
QUESTION

An unknown language uses the lowercase English letters, but in a different
alphabetical order. words is a list of words that is supposedly sorted by that
order. Return a string with every letter that appears in words, arranged in the
language's order. If no order could make the list sorted, return "".

As in a normal dictionary, a shorter word must come before a longer one that
starts with it. If several orders fit, any is correct, but every test here has
only one.

Example 1:
    words = ['wrt', 'wrf', 'er', 'ett', 'rftt']
    Answer: 'wertf'

Example 2:
    words = ['z', 'x']
    Answer: 'zx'

Example 3:
    words = ['z', 'x', 'z']
    Answer: ''

Limits:
    1 <= len(words) <= 100
    1 <= len(words[i]) <= 100
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def alienOrder(self, words: List[str]) -> str:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (['wrt', 'wrf', 'er', 'ett', 'rftt'], 'wertf'),
    (['z', 'x'], 'zx'),
    (['z', 'x', 'z'], ''),
    (['abc', 'ab'], ''),
]


def call(words):
    return Solution().alienOrder(words)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def alienOrder(self, words: List[str]) -> str:
#         adj = {char: set() for word in words for char in word}
#
#         for i in range(len(words) - 1):
#             w1, w2 = words[i], words[i + 1]
#             minLen = min(len(w1), len(w2))
#             if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
#                 return ""
#             for j in range(minLen):
#                 if w1[j] != w2[j]:
#                     print(w1[j], w2[j])
#                     adj[w1[j]].add(w2[j])
#                     break
#
#         visited = {}  # {char: bool} False visited, True current path
#         res = []
#
#         def dfs(char):
#             if char in visited:
#                 return visited[char]
#
#             visited[char] = True
#
#             for neighChar in adj[char]:
#                 if dfs(neighChar):
#                     return True
#
#             visited[char] = False
#             res.append(char)
#
#         for char in adj:
#             if dfs(char):
#                 return ""
#
#         res.reverse()
#         return "".join(res)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
