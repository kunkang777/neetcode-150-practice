# More tests for 141. Linked List Cycle
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], 0, True),
    ([1, 2], -1, False),
    ([1, 2], 1, True),
    ([1, 1, 1, 1], -1, False),
    ([1, 2, 3], 2, True),
    ([1, 2, 3], 0, True),
    ([1, 1, 1], 1, True),
    ([-21, 10, 17, 8, 4, 26, 5, 35, 33, -7, -16, 27, -12, 6, 29, -12, 5, 9, 20, 14, 14, 2, 13, -24, 21, 23, -21, 5], -1, False),
    ([-3], 0, True),
    ([1, 3, 1], 1, True),
    ([-1], -1, False),
    ([-3, 3, -1, 0], 1, True),
    ([1, -2, -2], -1, False),
    ([3, 1, 2, 1, 0, 3, 1], 0, True),
    ([3, 2, 3, 3, 3, -1], -1, False),
    ([0, 2], 0, True),
    ([-1, -2, -3], -1, False),
    ([1, 2, -3, 3], -1, False),
    ([0], -1, False),
    ([2], 0, True),
    ([3, -1, -2], 2, True),
    ([-3, -3, -2, 3, -1, -1, 1], 6, True),
    ([-2, 1, 3, 3, 1, 3, 1], 4, True),
    ([-1, 1, 1, 2, -2], 4, True),
    ([3], 0, True),
    ([1, -1, -2, 1, 2], 2, True),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (list(range(10000)), -1),
     lambda: False),
    (lambda: ([5] * 10000, 9999),
     lambda: True),
]
