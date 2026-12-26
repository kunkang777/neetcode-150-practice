# 23. Merge K Sorted Lists (Hard)
# https://leetcode.com/problems/merge-k-sorted-lists/
# https://neetcode.io/problems/merge-k-sorted-linked-lists/question

"""
QUESTION

lists holds the first nodes of several linked lists, each one sorted from
smallest to largest. Merge them all into one sorted linked list and return its
first node.

Linked lists are written as plain lists below.

Example 1:
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    Answer: [1, 1, 2, 3, 4, 4, 5, 6]

Example 2:
    lists = []
    Answer: []

Example 3:
    lists = [[]]
    Answer: []

Limits:
    0 <= len(lists) <= 10,000
    0 <= nodes in each list <= 500
    -10,000 <= node.val <= 10,000
    At most 10,000 nodes in total
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def mergeKLists(self, lists: List[ListNode]) -> ListNode:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([[1, 4, 5], [1, 3, 4], [2, 6]], [1, 1, 2, 3, 4, 4, 5, 6]),
    ([], []),
    ([[]], []),
]


def call(lists):
    return to_list(Solution().mergeKLists([linked_list(x) for x in lists]))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def mergeKLists(self, lists: List[ListNode]) -> ListNode:
#         if not lists or len(lists) == 0:
#             return None
#
#         while len(lists) > 1:
#             mergedLists = []
#             for i in range(0, len(lists), 2):
#                 l1 = lists[i]
#                 l2 = lists[i + 1] if (i + 1) < len(lists) else None
#                 mergedLists.append(self.mergeList(l1, l2))
#             lists = mergedLists
#         return lists[0]
#
#     def mergeList(self, l1, l2):
#         dummy = ListNode()
#         tail = dummy
#
#         while l1 and l2:
#             if l1.val < l2.val:
#                 tail.next = l1
#                 l1 = l1.next
#             else:
#                 tail.next = l2
#                 l2 = l2.next
#             tail = tail.next
#         if l1:
#             tail.next = l1
#         if l2:
#             tail.next = l2
#         return dummy.next
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
