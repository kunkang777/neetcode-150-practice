# 19. Remove Nth Node From End of List (Medium)
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/
# https://neetcode.io/problems/remove-node-from-end-of-linked-list/question

"""
QUESTION

Remove the nth node counting from the end of the linked list (n = 1 means the
last node). Return the first node of the list that is left.

Linked lists are written as plain lists below.

Example 1:
    head = [1, 2, 3, 4, 5]
    n = 2
    Answer: [1, 2, 3, 5]

Example 2:
    head = [1]
    n = 1
    Answer: []

Example 3:
    head = [1, 2]
    n = 1
    Answer: [1]

Limits:
    1 <= number of nodes <= 30
    0 <= node.val <= 100
    1 <= n <= number of nodes
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
    ([1], 1, []),
    ([1, 2], 1, [1]),
    ([1, 2], 2, [2]),
]


def call(head, n):
    return to_list(Solution().removeNthFromEnd(linked_list(head), n))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
#         dummy = ListNode(0, head)
#         left = dummy
#         right = head
#
#         while n > 0:
#             right = right.next
#             n -= 1
#
#         while right:
#             left = left.next
#             right = right.next
#
#         # delete
#         left.next = left.next.next
#         return dummy.next
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
