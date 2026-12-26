# 215. Kth Largest Element in An Array (Medium)
# https://leetcode.com/problems/kth-largest-element-in-an-array/
# https://neetcode.io/problems/kth-largest-element-in-an-array/question

"""
QUESTION

Return the kth largest number in nums. Repeated numbers each count, so this is
the kth item when sorted from largest to smallest.

Extra challenge: do it without sorting.

Example 1:
    nums = [3, 2, 1, 5, 6, 4]
    k = 2
    Answer: 5

Example 2:
    nums = [3, 2, 3, 1, 2, 4, 5, 5, 6]
    k = 4
    Answer: 4

Example 3:
    nums = [1]
    k = 1
    Answer: 1

Limits:
    1 <= k <= len(nums) <= 10,000
    -1000 <= nums[i] <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 2, 1, 5, 6, 4], 2, 5),
    ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
    ([1], 1, 1),
]


def call(nums, k):
    return Solution().findKthLargest(nums, k)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Solution: Sorting
# # Time Complexity:
# #   - Best Case: O(n*log(k))
# #   - Average Case: O(n*log(k))
# #   - Worst Case:O(n*log(k))
# # Extra Space Complexity: O(k)
# class Solution:
#     def findKthLargest(self, nums: List[int], k: int) -> int:
#         heapify(nums)
#         while len(nums) > k:
#             heappop(nums)
#         return nums[0]
#
# # Solution: Sorting
# # Time Complexity:
# #   - Best Case: O(n)
# #   - Average Case: O(n*log(n))
# #   - Worst Case:O(n*log(n))
# # Extra Space Complexity: O(n)
# class Solution1:
#     def findKthLargest(self, nums: List[int], k: int) -> int:
#         nums.sort()
#         return nums[len(nums) - k]
#
#
# # Solution: QuickSelect
# # Time Complexity: O(n)
# # Extra Space Complexity: O(n)
# class Solution2:
#     def findKthLargest(self, nums: List[int], k: int) -> int:
#         pivot = random.choice(nums)
#         left = [num for num in nums if num > pivot]
#         mid = [num for num in nums if num == pivot]
#         right = [num for num in nums if num < pivot]
#
#         length_left = len(left)
#         length_right = len(right)
#         length_mid = len(mid)
#         if k <= length_left:
#             return self.findKthLargest(left, k)
#         elif k > length_left + length_mid:
#             return self.findKthLargest(right, k - length_mid - length_left)
#         else:
#             return mid[0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
