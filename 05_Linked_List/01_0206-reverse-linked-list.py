# 206. Reverse Linked List (Easy)
# https://leetcode.com/problems/reverse-linked-list/
# https://neetcode.io/problems/reverse-a-linked-list/question

"""
QUESTION

head is the first node of a linked list. Reverse the list and return its new
first node.

Linked lists are written as plain lists below.

Example 1:
    head = [1, 2, 3, 4, 5]
    Answer: [5, 4, 3, 2, 1]

Example 2:
    head = [1, 2]
    Answer: [2, 1]

Example 3:
    head = []
    Answer: []

Limits:
    0 <= number of nodes <= 1000
    -1000 <= node.val <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
    ([1, 2], [2, 1]),
    ([], []),
]


def call(head):
    return to_list(Solution().reverseList(linked_list(head)))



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
#     def reverseList(self, head: ListNode) -> ListNode:
#         prev, curr = None, head
#
#         while curr:
#             temp = curr.next
#             curr.next = prev
#             prev = curr
#             curr = temp
#         return prev
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
