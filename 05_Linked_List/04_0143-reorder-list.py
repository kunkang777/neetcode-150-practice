# 143. Reorder List (Medium)
# https://leetcode.com/problems/reorder-list/
# https://neetcode.io/problems/reorder-linked-list/question

"""
QUESTION

Reorder a linked list so it goes: first node, last node, second node,
second-to-last node, and so on. Change the links between nodes, not the values
in them. Edit the list in place and return nothing.

Linked lists are written as plain lists below.

Example 1:
    head = [1, 2, 3, 4]
    Afterwards: [1, 4, 2, 3]

Example 2:
    head = [1, 2, 3, 4, 5]
    Afterwards: [1, 5, 2, 4, 3]

Example 3:
    head = [1]
    Afterwards: [1]

Limits:
    1 <= number of nodes <= 1000
    1 <= node.val <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def reorderList(self, head: ListNode) -> None:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 4], [1, 4, 2, 3]),
    ([1, 2, 3, 4, 5], [1, 5, 2, 4, 3]),
    ([1], [1]),
    ([1, 2], [1, 2]),
]


def call(values):
    head = linked_list(values)
    Solution().reorderList(head)
    return to_list(head)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def reorderList(self, head: ListNode) -> None:
#         # find middle
#         slow, fast = head, head.next
#         while fast and fast.next:
#             slow = slow.next
#             fast = fast.next.next
#
#         # reverse second half
#         second = slow.next
#         prev = slow.next = None
#         while second:
#             tmp = second.next
#             second.next = prev
#             prev = second
#             second = tmp
#
#         # merge two halfs
#         first, second = head, prev
#         while second:
#             tmp1, tmp2 = first.next, second.next
#             first.next = second
#             second.next = tmp1
#             first, second = tmp1, tmp2
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
