# 25. Reverse Nodes in K Group (Hard)
# https://leetcode.com/problems/reverse-nodes-in-k-group/
# https://neetcode.io/problems/reverse-nodes-in-k-group/question

"""
QUESTION

Reverse a linked list k nodes at a time and return the new first node. If fewer
than k nodes are left at the end, leave those as they are. Change the links
between nodes, not the values in them.

Linked lists are written as plain lists below.

Example 1:
    head = [1, 2, 3, 4, 5]
    k = 2
    Answer: [2, 1, 4, 3, 5]

Example 2:
    head = [1, 2, 3, 4, 5]
    k = 3
    Answer: [3, 2, 1, 4, 5]

Example 3:
    head = [1]
    k = 1
    Answer: [1]

Limits:
    1 <= k <= number of nodes <= 5000
    0 <= node.val <= 100
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 4, 5], 2, [2, 1, 4, 3, 5]),
    ([1, 2, 3, 4, 5], 3, [3, 2, 1, 4, 5]),
    ([1], 1, [1]),
    ([1, 2, 3, 4], 4, [4, 3, 2, 1]),
]


def call(head, k):
    return to_list(Solution().reverseKGroup(linked_list(head), k))



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
#         dummy = ListNode(0, head)
#         groupPrev = dummy
#
#         while True:
#             kth = self.getKth(groupPrev, k)
#             if not kth:
#                 break
#             groupNext = kth.next
#
#             # reverse group
#             prev, curr = kth.next, groupPrev.next
#             while curr != groupNext:
#                 tmp = curr.next
#                 curr.next = prev
#                 prev = curr
#                 curr = tmp
#
#             tmp = groupPrev.next
#             groupPrev.next = kth
#             groupPrev = tmp
#         return dummy.next
#
#     def getKth(self, curr, k):
#         while curr and k > 0:
#             curr = curr.next
#             k -= 1
#         return curr
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
