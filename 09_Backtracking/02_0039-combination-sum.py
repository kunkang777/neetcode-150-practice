# 39. Combination Sum (Medium)
# https://leetcode.com/problems/combination-sum/
# https://neetcode.io/problems/combination-target-sum/question

"""
QUESTION

candidates is a list of different positive numbers. Return every combination
that adds up to target. You may use the same number as many times as you like.
Two combinations are the same if they use the same numbers the same number of
times, so list each only once. Order doesn't matter.

Example 1:
    candidates = [2, 3, 6, 7]
    target = 7
    Answer: [[2, 2, 3], [7]]

Example 2:
    candidates = [2, 3, 5]
    target = 8
    Answer: [[2, 2, 2, 2], [2, 3, 3], [3, 5]]

Example 3:
    candidates = [2]
    target = 1
    Answer: []

Limits:
    1 <= len(candidates) <= 20
    2 <= candidates[i] <= 30
    2 <= target <= 30
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
    ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
    ([2], 1, []),
]


def call(candidates, target):
    return Solution().combinationSum(candidates, target)


def check(got, expected, *args):  # order does not matter
    return anyorder_nested(got) == anyorder_nested(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
#         res = []
#
#         def dfs(i, cur, total):
#             if total == target:
#                 res.append(cur.copy())
#                 return
#             if i >= len(candidates) or total > target:
#                 return
#
#             cur.append(candidates[i])
#             dfs(i, cur, total + candidates[i])
#             cur.pop()
#             dfs(i + 1, cur, total)
#
#         dfs(0, [], 0)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
