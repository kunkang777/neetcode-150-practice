# 518. Coin Change II (Medium)
# https://leetcode.com/problems/coin-change-ii/
# https://neetcode.io/problems/coin-change-ii/question

"""
QUESTION

coins lists the values of the coins you have, all different, with as many of
each as you need. Return the number of different combinations that add up to
amount. The order of coins doesn't matter, so 1 + 2 and 2 + 1 are the same.
Return 0 if it can't be done. There is one way to make 0.

Example 1:
    amount = 5
    coins = [1, 2, 5]
    Answer: 4

Example 2:
    amount = 3
    coins = [2]
    Answer: 0

Example 3:
    amount = 10
    coins = [10]
    Answer: 1

Limits:
    1 <= len(coins) <= 100
    1 <= coins[i] <= 5000
    0 <= amount <= 5000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (5, [1, 2, 5], 4),
    (3, [2], 0),
    (10, [10], 1),
    (0, [7], 1),
]


def call(amount, coins):
    return Solution().change(amount, coins)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def change(self, amount: int, coins: List[int]) -> int:
#         # MEMOIZATION
#         # Time: O(n*m)
#         # Memory: O(n*m)
#         cache = {}
#
#         def dfs(i, a):
#             if a == amount:
#                 return 1
#             if a > amount:
#                 return 0
#             if i == len(coins):
#                 return 0
#             if (i, a) in cache:
#                 return cache[(i, a)]
#
#             cache[(i, a)] = dfs(i, a + coins[i]) + dfs(i + 1, a)
#             return cache[(i, a)]
#
#         return dfs(0, 0)
#
#         # DYNAMIC PROGRAMMING
#         # Time: O(n*m)
#         # Memory: O(n*m)
#         dp = [[0] * (len(coins) + 1) for i in range(amount + 1)]
#         dp[0] = [1] * (len(coins) + 1)
#         for a in range(1, amount + 1):
#             for i in range(len(coins) - 1, -1, -1):
#                 dp[a][i] = dp[a][i + 1]
#                 if a - coins[i] >= 0:
#                     dp[a][i] += dp[a - coins[i]][i]
#         return dp[amount][0]
#
#         # DYNAMIC PROGRAMMING
#         # Time: O(n*m)
#         # Memory: O(n) where n = amount
#         dp = [0] * (amount + 1)
#         dp[0] = 1
#         for i in range(len(coins) - 1, -1, -1):
#             nextDP = [0] * (amount + 1)
#             nextDP[0] = 1
#
#             for a in range(1, amount + 1):
#                 nextDP[a] = dp[a]
#                 if a - coins[i] >= 0:
#                     nextDP[a] += nextDP[a - coins[i]]
#             dp = nextDP
#         return dp[amount]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
