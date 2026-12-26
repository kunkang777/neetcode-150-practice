# 347. Top K Frequent Elements (Medium)
# https://leetcode.com/problems/top-k-frequent-elements/
# https://neetcode.io/problems/top-k-elements-in-list/question

"""
QUESTION

Return the k numbers that appear most often in nums, in any order. The inputs
are chosen so there is only one correct set of k numbers.

Example 1:
    nums = [1, 1, 1, 2, 2, 3]
    k = 2
    Answer: [1, 2]

Example 2:
    nums = [1]
    k = 1
    Answer: [1]

Example 3:
    nums = [4, 4, 4, 5, 5, 6]
    k = 1
    Answer: [4]

Limits:
    1 <= len(nums) <= 10,000
    -1000 <= nums[i] <= 1000
    1 <= k <= how many different numbers nums has
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
    ([1], 1, [1]),
    ([4, 4, 4, 5, 5, 6], 1, [4]),
]


def call(nums, k):
    return Solution().topKFrequent(nums, k)


def check(got, expected, *args):  # order does not matter
    return anyorder(got) == anyorder(expected)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
#         count = {}
#         freq = [[] for i in range(len(nums) + 1)]
#
#         for n in nums:
#             count[n] = 1 + count.get(n, 0)
#         for n, c in count.items():
#             freq[c].append(n)
#
#         res = []
#         for i in range(len(freq) - 1, 0, -1):
#             res += freq[i]
#             if len(res) == k:
#                 return res
#
#
#         # O(n)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call, check)
