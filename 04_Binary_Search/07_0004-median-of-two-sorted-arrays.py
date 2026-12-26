# 4. Median of Two Sorted Arrays (Hard)
# https://leetcode.com/problems/median-of-two-sorted-arrays/
# https://neetcode.io/problems/median-of-two-sorted-arrays/question

"""
QUESTION

nums1 and nums2 are both sorted from smallest to largest. Return the median of
all their numbers combined: the middle one, or the average of the two middle
ones if the total count is even.

Your answer should run in O(log(m + n)) time.

Example 1:
    nums1 = [1, 3]
    nums2 = [2]
    Answer: 2.0

Example 2:
    nums1 = [1, 2]
    nums2 = [3, 4]
    Answer: 2.5

Example 3:
    nums1 = []
    nums2 = [1]
    Answer: 1.0

Limits:
    0 <= len(nums1), len(nums2) <= 1000
    There is at least one number in total
    -1,000,000 <= any number <= 1,000,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 3], [2], 2.0),
    ([1, 2], [3, 4], 2.5),
    ([], [1], 1.0),
    ([0, 0], [0, 0], 0.0),
    ([1, 2, 3], [4, 5, 6, 7], 4.0),
]


def call(nums1, nums2):
    return Solution().findMedianSortedArrays(nums1, nums2)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Time: log(min(n, m))
#
#
# class Solution:
#     def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
#         A, B = nums1, nums2
#         total = len(nums1) + len(nums2)
#         half = total // 2
#
#         if len(B) < len(A):
#             A, B = B, A
#
#         l, r = 0, len(A) - 1
#         while True:
#             i = (l + r) // 2  # A
#             j = half - i - 2  # B
#
#             Aleft = A[i] if i >= 0 else float("-infinity")
#             Aright = A[i + 1] if (i + 1) < len(A) else float("infinity")
#             Bleft = B[j] if j >= 0 else float("-infinity")
#             Bright = B[j + 1] if (j + 1) < len(B) else float("infinity")
#
#             # partition is correct
#             if Aleft <= Bright and Bleft <= Aright:
#                 # odd
#                 if total % 2:
#                     return min(Aright, Bright)
#                 # even
#                 return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
#             elif Aleft > Bright:
#                 r = i - 1
#             else:
#                 l = i + 1
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
