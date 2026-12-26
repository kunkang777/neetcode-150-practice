# 141. Linked List Cycle (Easy)
# https://leetcode.com/problems/linked-list-cycle/
# https://neetcode.io/problems/linked-list-cycle-detection/question

"""
QUESTION

Return True if the linked list loops back on itself, meaning that following
.next forever would bring you to a node you already visited. Otherwise return
False.

The tests use pos to build the loop: it is the index the last node links back
to, or -1 for no loop. Your function only receives head.

Linked lists are written as plain lists below.

Example 1:
    head = [3, 2, 0, -4]
    pos = 1
    Answer: True

Example 2:
    head = [1, 2]
    pos = 0
    Answer: True

Example 3:
    head = [1]
    pos = -1
    Answer: False

Limits:
    0 <= number of nodes <= 10,000
    -1000 <= node.val <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def hasCycle(self, head: ListNode) -> bool:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([3, 2, 0, -4], 1, True),
    ([1, 2], 0, True),
    ([1], -1, False),
    ([], -1, False),
]


def call(values, pos):  # pos = index the tail links back to (-1 = no cycle)
    head = linked_list(values)
    nodes = []
    node = head
    while node:
        nodes.append(node)
        node = node.next
    if pos >= 0:
        nodes[-1].next = nodes[pos]
    return Solution().hasCycle(head)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, x):
# #         self.val = x
# #         self.next = None
#
#
# class Solution:
#     def hasCycle(self, head: ListNode) -> bool:
#         slow, fast = head, head
#
#         while fast and fast.next:
#             slow = slow.next
#             fast = fast.next.next
#             if slow == fast:
#                 return True
#         return False
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
