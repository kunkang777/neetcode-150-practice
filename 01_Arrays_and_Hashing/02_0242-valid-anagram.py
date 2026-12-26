# 242. Valid Anagram (Easy)
# https://leetcode.com/problems/valid-anagram/
# https://neetcode.io/problems/is-anagram/question

"""
QUESTION

Decide whether t is an anagram of s. That means t uses exactly the same letters
as s, each the same number of times, in any order. Return True or False.

Example 1:
    s = 'anagram'
    t = 'nagaram'
    Answer: True

Example 2:
    s = 'rat'
    t = 'car'
    Answer: False

Example 3:
    s = 'a'
    t = 'ab'
    Answer: False

Limits:
    1 <= len(s), len(t) <= 50,000
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('anagram', 'nagaram', True),
    ('rat', 'car', False),
    ('a', 'ab', False),
]


def call(s, t):
    return Solution().isAnagram(s, t)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(s) != len(t):
#             return False
#
#         countS, countT = {}, {}
#
#         for i in range(len(s)):
#             countS[s[i]] = 1 + countS.get(s[i], 0)
#             countT[t[i]] = 1 + countT.get(t[i], 0)
#         return countS == countT
#
#
#     # easier solution
#     #return True if sorted(s) == sorted(t) else False
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
