# 76. Minimum Window Substring (Hard)
# https://leetcode.com/problems/minimum-window-substring/
# https://neetcode.io/problems/minimum-window-with-characters/question

"""
QUESTION

Find the shortest stretch of s that contains every character of t. If a
character appears twice in t, the stretch needs it at least twice, and so on.
Return that stretch, or "" if there isn't one. When an answer exists, there is
only one shortest stretch.

Example 1:
    s = 'ADOBECODEBANC'
    t = 'ABC'
    Answer: 'BANC'

Example 2:
    s = 'a'
    t = 'a'
    Answer: 'a'

Example 3:
    s = 'a'
    t = 'aa'
    Answer: ''

Limits:
    1 <= len(s), len(t) <= 100,000
    Uppercase and lowercase English letters
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('ADOBECODEBANC', 'ABC', 'BANC'),
    ('a', 'a', 'a'),
    ('a', 'aa', ''),
    ('aa', 'aa', 'aa'),
]


def call(s, t):
    return Solution().minWindow(s, t)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def minWindow(self, s: str, t: str) -> str:
#         if len(s) < len(t):
#             return ""
#
#         countT, window = {}, {}
#         for c in t:
#             countT[c] = 1 + countT.get(c, 0)
#
#         have, need = 0, len(countT)
#         res, resLen = [-1, -1], float("infinity")
#         l = 0
#         for r in range(len(s)):
#             c = s[r]
#             window[c] = 1 + window.get(c, 0)
#
#             if c in countT and window[c] == countT[c]:
#                 have += 1
#
#             while have == need:
#                 # update our result
#                 if (r - l + 1) < resLen:
#                     res = [l, r]
#                     resLen = r - l + 1
#                 # pop from the left of our window
#                 window[s[l]] -= 1
#                 if s[l] in countT and window[s[l]] < countT[s[l]]:
#                     have -= 1
#                 l += 1
#         l, r = res
#         return s[l : r + 1] if resLen != float("infinity") else ""
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
