# 846. Hand of Straights (Medium)
# https://leetcode.com/problems/hand-of-straights/
# https://neetcode.io/problems/hand-of-straights/question

"""
QUESTION

hand[i] is the number on a card. Return True if all the cards can be split into
groups of groupSize cards, where each group is a run of consecutive numbers
(like 3, 4, 5). Otherwise return False.

Example 1:
    hand = [1, 2, 3, 6, 2, 3, 4, 7, 8]
    groupSize = 3
    Answer: True

Example 2:
    hand = [1, 2, 3, 4, 5]
    groupSize = 4
    Answer: False

Example 3:
    hand = [1, 1, 2, 2]
    groupSize = 2
    Answer: True

Limits:
    1 <= len(hand) <= 10,000
    0 <= hand[i] <= 1000
    1 <= groupSize <= len(hand)
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 6, 2, 3, 4, 7, 8], 3, True),
    ([1, 2, 3, 4, 5], 4, False),
    ([1, 1, 2, 2], 2, True),
]


def call(hand, groupSize):
    return Solution().isNStraightHand(hand, groupSize)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
#         if len(hand) % groupSize:
#             return False
#
#         count = {}
#         for n in hand:
#             count[n] = 1 + count.get(n, 0)
#
#         minH = list(count.keys())
#         heapq.heapify(minH)
#         while minH:
#             first = minH[0]
#             for i in range(first, first + groupSize):
#                 if i not in count:
#                     return False
#                 count[i] -= 1
#                 if count[i] == 0:
#                     if i != minH[0]:
#                         return False
#                     heapq.heappop(minH)
#         return True
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
