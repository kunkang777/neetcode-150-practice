# 763. Partition Labels (Medium)
# https://leetcode.com/problems/partition-labels/
# https://neetcode.io/problems/partition-labels/question

"""
QUESTION

Cut S into as many pieces as possible so that no letter appears in more than one
piece. The pieces must stay in order, and joining them must give S again. Return
a list with the length of each piece.

Example 1:
    S = 'ababcbacadefegdehijhklij'
    Answer: [9, 7, 8]

Example 2:
    S = 'eccbbbbdec'
    Answer: [10]

Example 3:
    S = 'abc'
    Answer: [1, 1, 1]

Limits:
    1 <= len(S) <= 500
    Lowercase English letters only
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def partitionLabels(self, S: str) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ('ababcbacadefegdehijhklij', [9, 7, 8]),
    ('eccbbbbdec', [10]),
    ('abc', [1, 1, 1]),
]


def call(S):
    return Solution().partitionLabels(S)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def partitionLabels(self, S: str) -> List[int]:
#         count = {}
#         res = []
#         i, length = 0, len(S)
#         for j in range(length):
#             c = S[j]
#             count[c] = j
#
#         curLen = 0
#         goal = 0
#         while i < length:
#             c = S[i]
#             goal = max(goal, count[c])
#             curLen += 1
#
#             if goal == i:
#                 res.append(curLen)
#                 curLen = 0
#             i += 1
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
