# 2013. Detect Squares (Medium)
# https://leetcode.com/problems/detect-squares/
# https://neetcode.io/problems/count-squares/question
# On neetcode.io the class is called CountSquares.

"""
QUESTION

Build a class that stores points and counts squares:
- add([x, y]) stores a point. The same point can be added more than once, and
  each copy counts separately.
- count([x, y]) returns how many ways you can pick three stored points that form
  a square with [x, y] as the fourth corner. The square's sides must be
  horizontal and vertical, and its area must be more than 0.

Example:
    DetectSquares()
    add([3, 10])
    add([11, 2])
    add([3, 2])
    count([11, 10]) -> 1
    count([14, 8]) -> 0
    add([11, 2])
    count([11, 10]) -> 2

Limits:
    0 <= x, y <= 1000
"""

from __future__ import annotations

from _helpers import *


class DetectSquares:
    def __init__(self):
        # write your answer here
        pass

    def add(self, point: List[int]) -> None:
        # write your answer here
        pass

    def count(self, point: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
TESTS = [
    (['DetectSquares', 'add', 'add', 'add', 'count', 'count', 'add', 'count'], [[], [[3, 10]], [[11, 2]], [[3, 2]], [[11, 10]], [[14, 8]], [[11, 2]], [[11, 10]]], [None, None, None, None, 1, 0, None, 2]),
]


def call(operations, arguments):
    return run_operations(DetectSquares, operations, arguments)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class DetectSquares:
#     def __init__(self):
#         self.ptsCount = defaultdict(int)
#         self.pts = []
#
#     def add(self, point: List[int]) -> None:
#         self.ptsCount[tuple(point)] += 1
#         self.pts.append(point)
#
#     def count(self, point: List[int]) -> int:
#         res = 0
#         px, py = point
#         for x, y in self.pts:
#             if (abs(py - y) != abs(px - x)) or x == px or y == py:
#                 continue
#             res += self.ptsCount[(x, py)] * self.ptsCount[(px, y)]
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
