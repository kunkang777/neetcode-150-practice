# 239. Sliding Window Maximum (Hard)
# https://leetcode.com/problems/sliding-window-maximum/
# https://neetcode.io/problems/sliding-window-maximum/question

"""
QUESTION

A window that is k numbers wide starts at the left end of nums and moves right
one step at a time. Return a list with the largest number in the window at each
position.

Example 1:
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    Answer: [3, 3, 5, 5, 6, 7]

Example 2:
    nums = [1]
    k = 1
    Answer: [1]

Example 3:
    nums = [9, 8, 7, 6]
    k = 2
    Answer: [9, 8, 7]

Limits:
    1 <= len(nums) <= 100,000
    -10,000 <= nums[i] <= 10,000
    1 <= k <= len(nums)
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 3, -1, -3, 5, 3, 6, 7], 3, [3, 3, 5, 5, 6, 7]),
    ([1], 1, [1]),
    ([9, 8, 7, 6], 2, [9, 8, 7]),
]


def call(nums, k):
    return Solution().maxSlidingWindow(nums, k)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
#         output = []
#         q = collections.deque()  # index
#         l = r = 0
#         # O(n) O(n)
#         while r < len(nums):
#             # pop smaller values from q
#             while q and nums[q[-1]] < nums[r]:
#                 q.pop()
#             q.append(r)
#
#             # remove left val from window
#             if l > q[0]:
#                 q.popleft()
#
#             if (r + 1) >= k:
#                 output.append(nums[q[0]])
#                 l += 1
#             r += 1
#
#         return output
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
