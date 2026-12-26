# 155. Min Stack (Medium)
# https://leetcode.com/problems/min-stack/
# https://neetcode.io/problems/minimum-stack/question

"""
QUESTION

Build a stack that can also report its smallest value:
- push(val) adds a value to the top.
- pop() removes the top value.
- top() returns the top value.
- getMin() returns the smallest value in the stack.

Every operation must take O(1) time.

Example 1:
    MinStack()
    push(-2)
    push(0)
    push(-3)
    getMin() -> -3
    pop()
    top() -> 0
    getMin() -> -2

Example 2:
    MinStack()
    push(1)
    push(1)
    getMin() -> 1
    pop()
    getMin() -> 1

Limits:
    -2^31 <= val <= 2^31 - 1
    pop, top and getMin are never called on an empty stack
"""

from __future__ import annotations

from _helpers import *


class MinStack:
    def __init__(self):
        # write your answer here
        pass

    def push(self, val: int) -> None:
        # write your answer here
        pass

    def getMin(self) -> int:
        # write your answer here
        pass

    def pop(self) -> None:
        # write your answer here
        pass

    def top(self) -> int:
        # write your answer here
        pass


# ---------------- TESTS (add your own) ----------------
# Each test is (operations, arguments for each operation, expected results).
TESTS = [
    (['MinStack', 'push', 'push', 'push', 'getMin', 'pop', 'top', 'getMin'], [[], [-2], [0], [-3], [], [], [], []], [None, None, None, None, -3, None, 0, -2]),
    (['MinStack', 'push', 'push', 'getMin', 'pop', 'getMin'], [[], [1], [1], [], [], []], [None, None, None, 1, None, 1]),
]


def call(operations, arguments):
    return run_operations(MinStack, operations, arguments)



# # ============ REFERENCE SOLUTION (spoiler) ============
# # To use it: select the lines below and press Ctrl+/ to uncomment.
# class MinStack:
#     def __init__(self):
#         self.stack = []
#         self.minStack = []
#
#     def push(self, val: int) -> None:
#         self.stack.append(val)
#         val = min(val, self.minStack[-1] if self.minStack else val)
#         self.minStack.append(val)
#
#     def pop(self) -> None:
#         self.stack.pop()
#         self.minStack.pop()
#
#     def top(self) -> int:
#         return self.stack[-1]
#
#     def getMin(self) -> int:
#         return self.minStack[-1]
# # ============ END OF REFERENCE SOLUTION ============


if __name__ == "__main__":
    run(TESTS, call)
