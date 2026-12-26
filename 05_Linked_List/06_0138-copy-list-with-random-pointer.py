# 138. Copy List With Random Pointer (Medium)
# https://leetcode.com/problems/copy-list-with-random-pointer/
# https://neetcode.io/problems/copy-linked-list-with-random-pointer/question

"""
QUESTION

Each node in this linked list has a val, a next, and a random link that can
point to any node in the list or to None. Make a full copy of the list out of
brand-new nodes. The copy's next and random links must only point to nodes in
the copy. Return the copy's first node.

In the tests a list is written as [value, index of the random node] pairs.

Example 1:
    head = [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    Answer: [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]

Example 2:
    head = [[1, 1], [2, 1]]
    Answer: [[1, 1], [2, 1]]

Example 3:
    head = []
    Answer: []

Limits:
    0 <= number of nodes <= 100
    -100 <= node.val <= 100
    Values can repeat
"""

from __future__ import annotations

from _helpers import *


class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Node') -> 'Node':
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[7, None], [13, 0], [11, 4], [10, 2], [1, 0]], [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]),
    ([[1, 1], [2, 1]], [[1, 1], [2, 1]]),
    ([], []),
]


def call(pairs):  # each pair is [value, index of the random node]
    nodes = [Node(value) for value, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        nodes[i].next = nodes[i + 1] if i + 1 < len(nodes) else None
        nodes[i].random = None if r is None else nodes[r]
    node = Solution().copyRandomList(nodes[0] if nodes else None)
    copies = []
    while node:
        if node in nodes:
            return "you returned an original node, not a copy"
        copies.append(node)
        node = node.next
    return [[c.val, None if c.random is None else copies.index(c.random)] for c in copies]



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# """
# # Definition for a Node.
# class Node:
#     def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
#         self.val = int(x)
#         self.next = next
#         self.random = random
# """
#
#
# class Solution:
#     def copyRandomList(self, head: "Node") -> "Node":
#         oldToCopy = {None: None}
#
#         cur = head
#         while cur:
#             copy = Node(cur.val)
#             oldToCopy[cur] = copy
#             cur = cur.next
#         cur = head
#         while cur:
#             copy = oldToCopy[cur]
#             copy.next = oldToCopy[cur.next]
#             copy.random = oldToCopy[cur.random]
#             cur = cur.next
#         return oldToCopy[head]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
