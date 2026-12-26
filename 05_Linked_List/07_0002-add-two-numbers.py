# 2. Add Two Numbers (Medium)
# https://leetcode.com/problems/add-two-numbers/
# https://neetcode.io/problems/add-two-numbers/question

"""
QUESTION

Two whole numbers are stored as linked lists, one digit per node, with the ones
digit first (so 2 -> 4 -> 3 is 342). Add the numbers and return the sum as a
linked list in the same format. The numbers have no leading zeros, except the
number 0 itself.

Linked lists are written as plain lists below.

Example 1:
    l1 = [2, 4, 3]
    l2 = [5, 6, 4]
    Answer: [7, 0, 8]

Example 2:
    l1 = [0]
    l2 = [0]
    Answer: [0]

Example 3:
    l1 = [9, 9, 9]
    l2 = [1]
    Answer: [0, 0, 0, 1]

Limits:
    1 <= nodes in each list <= 100
    0 <= node.val <= 9
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([2, 4, 3], [5, 6, 4], [7, 0, 8]),
    ([0], [0], [0]),
    ([9, 9, 9], [1], [0, 0, 0, 1]),
]


def call(l1, l2):
    return to_list(Solution().addTwoNumbers(linked_list(l1), linked_list(l2)))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
#         dummy = ListNode()
#         cur = dummy
#
#         carry = 0
#         while l1 or l2 or carry:
#             v1 = l1.val if l1 else 0
#             v2 = l2.val if l2 else 0
#
#             # new digit
#             val = v1 + v2 + carry
#             carry = val // 10
#             val = val % 10
#             cur.next = ListNode(val)
#
#             # update ptrs
#             cur = cur.next
#             l1 = l1.next if l1 else None
#             l2 = l2.next if l2 else None
#
#         return dummy.next
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
