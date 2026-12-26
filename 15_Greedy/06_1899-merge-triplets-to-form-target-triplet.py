# 1899. Merge Triplets to Form Target Triplet (Medium)
# https://leetcode.com/problems/merge-triplets-to-form-target-triplet/
# https://neetcode.io/problems/merge-triplets-to-form-target/question

"""
QUESTION

triplets is a list of three-number lists, and target is one three-number list.
In one step, pick two triplets and replace one of them with the larger value at
each of the three places. You can do this any number of times, including none.
Return True if you can end up with target as one of the triplets, otherwise
False.

Example 1:
    triplets = [
        [2, 5, 3],
        [1, 8, 4],
        [1, 7, 5],
    ]
    target = [2, 7, 5]
    Answer: True

Example 2:
    triplets = [
        [3, 4, 5],
        [4, 5, 6],
    ]
    target = [3, 2, 5]
    Answer: False

Example 3:
    triplets = [
        [2, 5, 3],
        [2, 3, 4],
        [1, 2, 5],
        [5, 2, 3],
    ]
    target = [5, 5, 5]
    Answer: True

Limits:
    1 <= len(triplets) <= 1000
    1 <= every number <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5], True),
    ([[3, 4, 5], [4, 5, 6]], [3, 2, 5], False),
    ([[2, 5, 3], [2, 3, 4], [1, 2, 5], [5, 2, 3]], [5, 5, 5], True),
]


def call(triplets, target):
    return Solution().mergeTriplets(triplets, target)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
#         good = set()
#
#         for t in triplets:
#             if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
#                 continue
#             for i, v in enumerate(t):
#                 if v == target[i]:
#                     good.add(i)
#         return len(good) == 3
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
