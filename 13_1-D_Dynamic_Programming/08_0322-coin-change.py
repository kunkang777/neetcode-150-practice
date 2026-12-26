# 322. Coin Change (Medium)
# https://leetcode.com/problems/coin-change/
# https://neetcode.io/problems/coin-change/question

"""
QUESTION

coins lists the values of the coins you have, with as many of each as you need.
Return the fewest coins that add up to exactly amount, or -1 if it can't be
done. An amount of 0 needs 0 coins.

Example 1:
    coins = [1, 2, 5]
    amount = 11
    Answer: 3

Example 2:
    coins = [2]
    amount = 3
    Answer: -1

Example 3:
    coins = [1]
    amount = 0
    Answer: 0

Limits:
    1 <= len(coins) <= 10
    1 <= coins[i] <= 2^31 - 1
    0 <= amount <= 10,000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 5], 11, 3),
    ([2], 3, -1),
    ([1], 0, 0),
    ([186, 419, 83, 408], 6249, 20),
]


def call(coins, amount):
    return Solution().coinChange(coins, amount)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def coinChange(self, coins: List[int], amount: int) -> int:
#         dp = [amount + 1] * (amount + 1)
#         dp[0] = 0
#
#         for a in range(1, amount + 1):
#             for c in coins:
#                 if a - c >= 0:
#                     dp[a] = min(dp[a], 1 + dp[a - c])
#         return dp[amount] if dp[amount] != amount + 1 else -1
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
