# 703. Kth Largest Element in a Stream (Easy)
# https://leetcode.com/problems/kth-largest-element-in-a-stream/
# https://neetcode.io/problems/kth-largest-integer-in-a-stream/question

"""
QUESTION

Build a class that keeps track of the kth largest number as new numbers arrive:
- KthLargest(k, nums) starts with k and a first list of numbers.
- add(val) adds a number, then returns the kth largest number so far. Repeated
  numbers each count.

Example 1:
    KthLargest(3, [4, 5, 8, 2])
    add(3) -> 4
    add(5) -> 5
    add(10) -> 5
    add(9) -> 8
    add(4) -> 8

Example 2:
    KthLargest(1, [])
    add(-3) -> -3
    add(2) -> 2

Limits:
    1 <= k <= 1000
    0 <= len(nums) <= 1000
    -1000 <= any number <= 1000
    At most 10,000 calls to add
    There are always at least k numbers when add returns
"""

from __future__ import annotations

from _helpers import *


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        # write your answer here
        pass

    def add(self, val: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
TESTS = [
    (['KthLargest', 'add', 'add', 'add', 'add', 'add'], [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]], [None, 4, 5, 5, 8, 8]),
    (['KthLargest', 'add', 'add'], [[1, []], [-3], [2]], [None, -3, 2]),
]


def call(operations, arguments):
    return run_operations(KthLargest, operations, arguments)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class KthLargest:
#     def __init__(self, k: int, nums: List[int]):
#         # minHeap w/ K largest integers
#         self.minHeap, self.k = nums, k
#         heapq.heapify(self.minHeap)
#         while len(self.minHeap) > k:
#             heapq.heappop(self.minHeap)
#
#     def add(self, val: int) -> int:
#         heapq.heappush(self.minHeap, val)
#         if len(self.minHeap) > self.k:
#             heapq.heappop(self.minHeap)
#         return self.minHeap[0]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
