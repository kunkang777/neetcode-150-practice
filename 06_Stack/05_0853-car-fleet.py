# 853. Car Fleet (Medium)
# https://leetcode.com/problems/car-fleet/
# https://neetcode.io/problems/car-fleet/question

"""
QUESTION

Several cars are driving on a one-lane road to the same place, target miles from
the start. Car i begins at position[i] and drives at speed[i] miles per hour.

Cars can't pass each other. A car that catches up to a slower one joins it, and
they continue together at the slower speed. A group like this, or a single car
on its own, is a fleet. A car that catches up exactly at the target still joins
the fleet. Return how many fleets arrive.

Example 1:
    target = 12
    position = [10, 8, 0, 5, 3]
    speed = [2, 4, 1, 1, 3]
    Answer: 3

Example 2:
    target = 10
    position = [3]
    speed = [3]
    Answer: 1

Example 3:
    target = 100
    position = [0, 2, 4]
    speed = [4, 2, 1]
    Answer: 1

Limits:
    1 <= number of cars <= 100,000
    0 < target <= 1,000,000
    0 < speed[i] <= 1,000,000
    0 <= position[i] < target
    All starting positions are different
"""

from __future__ import annotations

from _helpers import *


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (input, input, ..., expected answer).
TESTS = [
    (12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3], 3),
    (10, [3], [3], 1),
    (100, [0, 2, 4], [4, 2, 1], 1),
]


def call(target, position, speed):
    return Solution().carFleet(target, position, speed)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class Solution:
#     def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
#         pair = [(p, s) for p, s in zip(position, speed)]
#         pair.sort(reverse=True)
#         stack = []
#         for p, s in pair:  # Reverse Sorted Order
#             stack.append((target - p) / s)
#             if len(stack) >= 2 and stack[-1] <= stack[-2]:
#                 stack.pop()
#         return len(stack)
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
