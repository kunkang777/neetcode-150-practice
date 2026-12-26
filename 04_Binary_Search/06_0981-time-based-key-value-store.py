# 981. Time Based Key Value Store (Medium)
# https://leetcode.com/problems/time-based-key-value-store/
# https://neetcode.io/problems/time-based-key-value-store/question

"""
QUESTION

Build a TimeMap that remembers several values for the same key, each saved at a
time:
- set(key, value, timestamp) saves the value for the key at that time.
- get(key, timestamp) returns the value with the latest saved time that is not
  after timestamp. If there is none, it returns "".

Example:
    TimeMap()
    set('foo', 'bar', 1)
    get('foo', 1) -> 'bar'
    get('foo', 3) -> 'bar'
    set('foo', 'bar2', 4)
    get('foo', 4) -> 'bar2'
    get('foo', 5) -> 'bar2'
    get('foo', 0) -> ''

Limits:
    1 <= len(key), len(value) <= 100
    Lowercase English letters and digits
    0 <= timestamp <= 10,000,000
    Times passed to set always increase
    At most 200,000 calls in total
"""

from __future__ import annotations

from _helpers import *


class TimeMap:
    def __init__(self):
        # write your answer here
        pass

    def set(self, key: str, value: str, timestamp: int) -> None:
        # write your answer here
        pass

    def get(self, key: str, timestamp: int) -> str:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
TESTS = [
    (['TimeMap', 'set', 'get', 'get', 'set', 'get', 'get', 'get'], [[], ['foo', 'bar', 1], ['foo', 1], ['foo', 3], ['foo', 'bar2', 4], ['foo', 4], ['foo', 5], ['foo', 0]], [None, None, 'bar', 'bar', None, 'bar2', 'bar2', '']),
]


def call(operations, arguments):
    return run_operations(TimeMap, operations, arguments)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class TimeMap:
#     def __init__(self):
#         """
#         Initialize your data structure here.
#         """
#         self.keyStore = {}  # key : list of [val, timestamp]
#
#     def set(self, key: str, value: str, timestamp: int) -> None:
#         if key not in self.keyStore:
#             self.keyStore[key] = []
#         self.keyStore[key].append([value, timestamp])
#
#     def get(self, key: str, timestamp: int) -> str:
#         res, values = "", self.keyStore.get(key, [])
#         l, r = 0, len(values) - 1
#         while l <= r:
#             m = (l + r) // 2
#             if values[m][1] <= timestamp:
#                 res = values[m][0]
#                 l = m + 1
#             else:
#                 r = m - 1
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
