# 40. Combination Sum II (Medium)
# https://leetcode.com/problems/combination-sum-ii/
# https://neetcode.io/problems/combination-target-sum-ii/question

"""
QUESTION

Return every different combination of numbers from candidates that adds up to
target. Each item in the list can be used at most once per combination. The list
may contain repeated values, but your answer must not list the same combination
twice. Order doesn't matter.

Example 1:
    candidates = [10, 1, 2, 7, 6, 1, 5]
    target = 8
    Answer: [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]

Example 2:
    candidates = [2, 5, 2, 1, 2]
    target = 5
    Answer: [[1, 2, 2], [5]]

Example 3:
    candidates = [2]
    target = 1
    Answer: []

Limits:
    1 <= len(candidates) <= 100
    1 <= candidates[i] <= 50
    1 <= target <= 30
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([10, 1, 2, 7, 6, 1, 5], 8, [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]),
    ([2, 5, 2, 1, 2], 5, [[1, 2, 2], [5]]),
    ([2], 1, []),
]


def call(candidates, target):
    return Solution().combinationSum2(candidates, target)


def check(got, expected, *args):  # order does not matter
    return anyorder_nested(got) == anyorder_nested(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
#         candidates.sort()
#
#         res = []
#
#         def backtrack(cur, pos, target):
#             if target == 0:
#                 res.append(cur.copy())
#                 return
#             if target <= 0:
#                 return
#
#             prev = -1
#             for i in range(pos, len(candidates)):
#                 if candidates[i] == prev:
#                     continue
#                 cur.append(candidates[i])
#                 backtrack(cur, i + 1, target - candidates[i])
#                 cur.pop()
#                 prev = candidates[i]
#
#         backtrack([], 0, target)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
