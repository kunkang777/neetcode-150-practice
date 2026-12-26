# 121. Best Time to Buy and Sell Stock (Easy)
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# https://neetcode.io/problems/buy-and-sell-crypto/question

"""
QUESTION

prices[i] is the price of a stock on day i. You may buy on one day and sell on
one later day. Return the biggest profit you can make. If no trade makes money,
return 0.

Example 1:
    prices = [7, 1, 5, 3, 6, 4]
    Answer: 5

Example 2:
    prices = [7, 6, 4, 3, 1]
    Answer: 0

Example 3:
    prices = [1, 2]
    Answer: 1

Limits:
    1 <= len(prices) <= 100,000
    0 <= prices[i] <= 10,000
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
    ([7, 1, 5, 3, 6, 4], 5),
    ([7, 6, 4, 3, 1], 0),
    ([1, 2], 1),
    ([2, 4, 1], 2),
]


def call(prices):
    return Solution().maxProfit(prices)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         res = 0
#
#         lowest = prices[0]
#         for price in prices:
#             if price < lowest:
#                 lowest = price
#             res = max(res, price - lowest)
#         return res
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
