# 146. Lru Cache (Medium)
# https://leetcode.com/problems/lru-cache/
# https://neetcode.io/problems/lru-cache/question

"""
QUESTION

Build an LRU (least recently used) cache that holds up to capacity keys:
- get(key) returns the key's value, or -1 if it isn't stored.
- put(key, value) adds the key or updates it. If this makes the cache too full,
  remove the key that has gone unused the longest.

Both get and put count as using a key. Both should take O(1) time on average.

Example 1:
    LRUCache(2)
    put(1, 1)
    put(2, 2)
    get(1) -> 1
    put(3, 3)
    get(2) -> -1
    put(4, 4)
    get(1) -> -1
    get(3) -> 3
    get(4) -> 4

Example 2:
    LRUCache(1)
    put(1, 1)
    put(1, 5)
    put(2, 2)
    get(1) -> -1

Limits:
    1 <= capacity <= 3000
    0 <= key <= 10,000
    0 <= value <= 100,000
    At most 200,000 calls in total
"""

from __future__ import annotations

from _helpers import *


class LRUCache:
    def __init__(self, capacity: int):
        # write your answer here
        pass

    def put(self, key: int, value: int) -> None:
        # write your answer here
        pass

    def get(self, key: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
TESTS = [
    (['LRUCache', 'put', 'put', 'get', 'put', 'get', 'put', 'get', 'get', 'get'], [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]], [None, None, None, 1, None, -1, None, -1, 3, 4]),
    (['LRUCache', 'put', 'put', 'put', 'get'], [[1], [1, 1], [1, 5], [2, 2], [1]], [None, None, None, None, -1]),
]


def call(operations, arguments):
    return run_operations(LRUCache, operations, arguments)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Node:
#     def __init__(self, key, val):
#         self.key, self.val = key, val
#         self.prev = self.next = None
#
#
# class LRUCache:
#     def __init__(self, capacity: int):
#         self.cap = capacity
#         self.cache = {}  # map key to node
#
#         self.left, self.right = Node(0, 0), Node(0, 0)
#         self.left.next, self.right.prev = self.right, self.left
#
#     # remove node from list
#     def remove(self, node):
#         prev, nxt = node.prev, node.next
#         prev.next, nxt.prev = nxt, prev
#
#     # insert node at right
#     def insert(self, node):
#         prev, nxt = self.right.prev, self.right
#         prev.next = nxt.prev = node
#         node.next, node.prev = nxt, prev
#
#     def get(self, key: int) -> int:
#         if key in self.cache:
#             self.remove(self.cache[key])
#             self.insert(self.cache[key])
#             return self.cache[key].val
#         return -1
#
#     def put(self, key: int, value: int) -> None:
#         if key in self.cache:
#             self.remove(self.cache[key])
#         self.cache[key] = Node(key, value)
#         self.insert(self.cache[key])
#
#         if len(self.cache) > self.cap:
#             # remove from the list and delete the LRU from hashmap
#             lru = self.left.next
#             self.remove(lru)
#             del self.cache[lru.key]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
