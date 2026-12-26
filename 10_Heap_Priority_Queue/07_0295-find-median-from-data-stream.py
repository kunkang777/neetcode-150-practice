# 295. Find Median From Data Stream (Hard)
# https://leetcode.com/problems/find-median-from-data-stream/
# https://neetcode.io/problems/find-median-in-a-data-stream/question

"""
QUESTION

Build a class that can report the median of the numbers it has seen:
- addNum(num) adds a number.
- findMedian() returns the middle number in sorted order, or the average of the
  two middle ones if the count is even.

Example 1:
    MedianFinder()
    addNum(1)
    addNum(2)
    findMedian() -> 1.5
    addNum(3)
    findMedian() -> 2.0

Example 2:
    MedianFinder()
    addNum(-1)
    findMedian() -> -1.0
    addNum(-2)
    findMedian() -> -1.5

Limits:
    -100,000 <= num <= 100,000
    At most 50,000 calls
    findMedian is only called after at least one addNum
"""

from __future__ import annotations

from _helpers import *


class MedianFinder:
    def __init__(self):
        # write your answer here
        pass

    def addNum(self, num: int) -> None:
        # write your answer here
        pass

    def findMedian(self) -> float:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
TESTS = [
    (['MedianFinder', 'addNum', 'addNum', 'findMedian', 'addNum', 'findMedian'], [[], [1], [2], [], [3], []], [None, None, None, 1.5, None, 2.0]),
    (['MedianFinder', 'addNum', 'findMedian', 'addNum', 'findMedian'], [[], [-1], [], [-2], []], [None, None, -1.0, None, -1.5]),
]


def call(operations, arguments):
    return run_operations(MedianFinder, operations, arguments)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class MedianFinder:
#     def __init__(self):
#         """
#         initialize your data structure here.
#         """
#         # two heaps, large, small, minheap, maxheap
#         # heaps should be equal size
#         self.small, self.large = [], []  # maxHeap, minHeap (python default)
#
#     def addNum(self, num: int) -> None:
#         if self.large and num > self.large[0]:
#             heapq.heappush(self.large, num)
#         else:
#             heapq.heappush(self.small, -1 * num)
#
#         if len(self.small) > len(self.large) + 1:
#             val = -1 * heapq.heappop(self.small)
#             heapq.heappush(self.large, val)
#         if len(self.large) > len(self.small) + 1:
#             val = heapq.heappop(self.large)
#             heapq.heappush(self.small, -1 * val)
#
#     def findMedian(self) -> float:
#         if len(self.small) > len(self.large):
#             return -1 * self.small[0]
#         elif len(self.large) > len(self.small):
#             return self.large[0]
#         return (-1 * self.small[0] + self.large[0]) / 2.0
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
