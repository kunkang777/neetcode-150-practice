# 309. Best Time to Buy and Sell Stock With Cooldown (Medium)
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/
# https://neetcode.io/problems/buy-and-sell-crypto-with-cooldown/question

"""
QUESTION

prices[i] is the price of a stock on day i. You can buy and sell as many times
as you like, but can only hold one share at a time. After selling, you must wait
one full day before buying again. Return the biggest total profit you can make.

Example 1:
    prices = [1, 2, 3, 0, 2]
    Answer: 3

Example 2:
    prices = [1]
    Answer: 0

Example 3:
    prices = [2, 1]
    Answer: 0

Limits:
    1 <= len(prices) <= 5000
    0 <= prices[i] <= 1000
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    ([1, 2, 3, 0, 2], 3),
    ([1], 0),
    ([2, 1], 0),
    ([1, 2, 4], 3),
]


def call(prices):
    return Solution().maxProfit(prices)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         # State: Buying or Selling?
#         # If Buy -> i + 1
#         # If Sell -> i + 2
#
#         dp = {}  # key=(i, buying) val=max_profit
#
#         def dfs(i, buying):
#             if i >= len(prices):
#                 return 0
#             if (i, buying) in dp:
#                 return dp[(i, buying)]
#
#             cooldown = dfs(i + 1, buying)
#             if buying:
#                 buy = dfs(i + 1, not buying) - prices[i]
#                 dp[(i, buying)] = max(buy, cooldown)
#             else:
#                 sell = dfs(i + 2, not buying) + prices[i]
#                 dp[(i, buying)] = max(sell, cooldown)
#             return dp[(i, buying)]
#
#         return dfs(0, True)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
