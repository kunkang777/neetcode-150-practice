# 21. Merge Two Sorted Lists (Easy)
# https://leetcode.com/problems/merge-two-sorted-lists/
# https://neetcode.io/problems/merge-two-sorted-linked-lists/question

"""
QUESTION

list1 and list2 are the first nodes of two sorted linked lists. Join them into
one sorted list, built from the existing nodes, and return its first node.

Linked lists are written as plain lists below.

Example 1:
    list1 = [1, 2, 4]
    list2 = [1, 3, 4]
    Answer: [1, 1, 2, 3, 4, 4]

Example 2:
    list1 = []
    list2 = []
    Answer: []

Example 3:
    list1 = []
    list2 = [0]
    Answer: [0]

Limits:
    0 <= nodes in each list <= 100
    -100 <= node.val <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
    ([], [], []),
    ([], [0], [0]),
]


def call(list1, list2):
    return to_list(Solution().mergeTwoLists(linked_list(list1), linked_list(list2)))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
#
# # Iterative
# class Solution:
#     def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
#         dummy = node = ListNode()
#
#         while list1 and list2:
#             if list1.val < list2.val:
#                 node.next = list1
#                 list1 = list1.next
#             else:
#                 node.next = list2
#                 list2 = list2.next
#             node = node.next
#
#         node.next = list1 or list2
#
#         return dummy.next
#
# # Recursive
# class Solution:
#     def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
#         if not list1:
#             return list2
#         if not list2:
#             return list1
#         lil, big = (list1, list2) if list1.val < list2.val else (list2, list1)
#         lil.next = self.mergeTwoLists(lil.next, big)
#         return lil
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
