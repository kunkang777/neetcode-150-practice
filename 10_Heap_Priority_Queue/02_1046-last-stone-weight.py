# 1046. Last Stone Weight (Easy)
# https://leetcode.com/problems/last-stone-weight/
# https://neetcode.io/problems/last-stone-weight/question

"""
QUESTION

stones holds the weights of some stones. Keep smashing the two heaviest
together. If they weigh the same, both are destroyed. If not, the lighter one is
destroyed and the heavier one keeps the difference in weight. Stop when at most
one stone is left. Return its weight, or 0 if none are left.

Example 1:
    stones = [2, 7, 4, 1, 8, 1]
    Answer: 1

Example 2:
    stones = [1]
    Answer: 1

Example 3:
    stones = [2, 2]
    Answer: 0

Limits:
    1 <= len(stones) <= 20
    1 <= stones[i] <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def lastStoneWeight(self, stones):
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 7, 4, 1, 8, 1], 1),
    ([1], 1),
    ([2, 2], 0),
]


def call(stones):
    return Solution().lastStoneWeight(stones)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def lastStoneWeight(self, stones: List[int]) -> int:
#         stones = [-s for s in stones]
#         heapq.heapify(stones)
#
#         while len(stones) > 1:
#             first = heapq.heappop(stones)
#             second = heapq.heappop(stones)
#             if second > first:
#                 heapq.heappush(stones, first - second)
#
#         stones.append(0)
#         return abs(stones[0])
#
# # There's a private _heapify_max method.
# # https://github.com/python/cpython/blob/1170d5a292b46f754cd29c245a040f1602f70301/Lib/heapq.py#L198
# class Solution(object):
#     def lastStoneWeight(self, stones):
#         heapq._heapify_max(stones)
#         while len(stones) > 1:
#             max_stone = heapq._heappop_max(stones)
#             diff = max_stone - stones[0]
#             if diff:
#                 heapq._heapreplace_max(stones, diff)
#             else:
#                 heapq._heappop_max(stones)
#
#         stones.append(0)
#         return stones[0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
