# 567. Permutation in String (Medium)
# https://leetcode.com/problems/permutation-in-string/
# https://neetcode.io/problems/permutation-string/question

"""
QUESTION

Return True if some stretch of s2 (characters next to each other) is a
rearrangement of s1. Otherwise return False.

Example 1:
    s1 = 'ab'
    s2 = 'eidbaooo'
    Answer: True

Example 2:
    s1 = 'ab'
    s2 = 'eidboaoo'
    Answer: False

Example 3:
    s1 = 'a'
    s2 = 'a'
    Answer: True

Limits:
    1 <= len(s1), len(s2) <= 10,000
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('ab', 'eidbaooo', True),
    ('ab', 'eidboaoo', False),
    ('a', 'a', True),
    ('abc', 'ab', False),
]


def call(s1, s2):
    return Solution().checkInclusion(s1, s2)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def checkInclusion(self, s1: str, s2: str) -> bool:
#         if len(s1) > len(s2):
#             return False
#
#         s1Count, s2Count = [0] * 26, [0] * 26
#         for i in range(len(s1)):
#             s1Count[ord(s1[i]) - ord("a")] += 1
#             s2Count[ord(s2[i]) - ord("a")] += 1
#
#         matches = 0
#         for i in range(26):
#             matches += 1 if s1Count[i] == s2Count[i] else 0
#
#         l = 0
#         for r in range(len(s1), len(s2)):
#             if matches == 26:
#                 return True
#
#             index = ord(s2[r]) - ord("a")
#             s2Count[index] += 1
#             if s1Count[index] == s2Count[index]:
#                 matches += 1
#             elif s1Count[index] + 1 == s2Count[index]:
#                 matches -= 1
#
#             index = ord(s2[l]) - ord("a")
#             s2Count[index] -= 1
#             if s1Count[index] == s2Count[index]:
#                 matches += 1
#             elif s1Count[index] - 1 == s2Count[index]:
#                 matches -= 1
#             l += 1
#         return matches == 26
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
