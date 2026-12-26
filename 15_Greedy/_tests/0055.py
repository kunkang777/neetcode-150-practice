# More tests for 55. Jump Game
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1, 0], True),
    ([0, 1], False),
    ([0, 2, 3], False),
    ([1, 0, 1, 0], False),
    ([2, 0], True),
    ([1, 1, 0, 1], False),
    ([2, 5, 0, 0], True),
    ([3, 0, 8, 2, 0, 0, 1], True),
    ([1, 2, 0, 1], True),
    ([5, 0, 0, 0], True),
    ([1], True),
    ([1, 1, 3, 3, 2], True),
    ([3], True),
    ([2, 0, 1, 3, 2, 1, 3, 1], True),
    ([2, 0, 1, 1, 0, 0, 1, 3], False),
    ([0, 3, 2, 1, 0], False),
    ([2], True),
    ([0, 0, 0, 2, 1], False),
    ([1, 1], True),
    ([2, 1, 0, 3, 3, 3, 0], False),
    ([3, 0, 0, 0, 1, 3], False),
    ([2, 0, 0, 3, 1, 0, 0], False),
    ([3, 2, 1, 1], True),
    ([0, 0, 0, 1, 1], False),
    ([0, 0], False),
    ([0, 2, 1, 2, 1], False),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ([max(0, 998 - i) for i in range(1000)],),
     lambda: False),
]
