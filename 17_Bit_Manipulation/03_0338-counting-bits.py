# 338. Counting Bits (Easy)
# https://leetcode.com/problems/counting-bits/
# https://neetcode.io/problems/counting-bits/question

"""
QUESTION

Return a list of n + 1 numbers, where position i is how many 1s there are when i
is written in binary.

Extra challenge: do it in O(n) time.

Example 1:
    n = 2
    Answer: [0, 1, 1]

Example 2:
    n = 5
    Answer: [0, 1, 1, 2, 1, 2]

Example 3:
    n = 0
    Answer: [0]

Limits:
    0 <= n <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def countBits(self, n: int) -> List[int]:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (2, [0, 1, 1]),
    (5, [0, 1, 1, 2, 1, 2]),
    (0, [0]),
]


def call(n):
    return Solution().countBits(n)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def countBits(self, n: int) -> List[int]:
#         dp = [0] * (n + 1)
#         offset = 1
#
#         for i in range(1, n + 1):
#             if offset * 2 == i:
#                 offset = i
#             dp[i] = 1 + dp[i - offset]
#         return dp
#
# # Another dp solution
# class Solution2:
#     def countBits(self, n: int) -> List[int]:
#         res = [0] * (n + 1)
#         for i in range(1, n + 1):
#             if i % 2 == 1:
#                 res[i] = res[i - 1] + 1
#             else:
#                 res[i] = res[i // 2]
#         return res
# # This solution is based on the division of odd and even numbers. 
# # I think it's easier to understand.
# # This is my full solution, covering the details: https://leetcode.com/problems/counting-bits/solutions/4411054/odd-and-even-numbers-a-easier-to-understanding-way-of-dp/
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
