# 875. Koko Eating Bananas (Medium)
# https://leetcode.com/problems/koko-eating-bananas/
# https://neetcode.io/problems/eating-bananas/question

"""
QUESTION

piles[i] is the number of bananas in pile i. Koko picks an eating speed of k
bananas per hour. Each hour she chooses one pile and eats k bananas from it. If
the pile has fewer than k, she finishes it and eats nothing else that hour.
Return the smallest whole number k that lets her finish every pile within h
hours.

Example 1:
    piles = [3, 6, 7, 11]
    h = 8
    Answer: 4

Example 2:
    piles = [30, 11, 23, 4, 20]
    h = 5
    Answer: 30

Example 3:
    piles = [30, 11, 23, 4, 20]
    h = 6
    Answer: 23

Limits:
    1 <= len(piles) <= 10,000
    len(piles) <= h <= 1,000,000,000
    1 <= piles[i] <= 1,000,000,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 6, 7, 11], 8, 4),
    ([30, 11, 23, 4, 20], 5, 30),
    ([30, 11, 23, 4, 20], 6, 23),
]


def call(piles, h):
    return Solution().minEatingSpeed(piles, h)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def minEatingSpeed(self, piles: List[int], h: int) -> int:
#         l, r = 1, max(piles)
#         res = r
#
#         while l <= r:
#             k = (l + r) // 2
#
#             totalTime = 0
#             for p in piles:
#                 totalTime += math.ceil(float(p) / k)
#             if totalTime <= h:
#                 res = k
#                 r = k - 1
#             else:
#                 l = k + 1
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
