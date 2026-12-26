# More tests for 100. Same Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([], [1], False),
    ([1], [], False),
    ([1], [1], True),
    ([1], [2], False),
    ([1, 2, 3], [1, 2, 4], False),
    ([1, 2, 3], [1, 2], False),
    ([1, 2], [1, 2, 3], False),
    ([1, None, 2, 3], [1, None, 2, None, 3], False),
    ([3, 3, None, None, 1, None, 3, 2], [3, 3, None, None, 1, 3, None, 2], False),
    ([2, 0, None, 1], [2, 0, None, 1], True),
    ([3], [3], True),
    ([3, None, 0, None, 2, None, 2, 2, None, 3], [3, None, 0, None, 2, None, 2, 2, None, 3], True),
    ([1, 1, 2, None, None, 1, 0], [1, 1, 2, None, None, 1, 0], True),
    ([3, 2, None, None, 2], [4, 2, None, None, 2], False),
    ([1, None, 2], [1, None, 2, 0], False),
    ([2, 3], [2, 3], True),
    ([0, 1, 3, None, 3, None, 2], [0, 1, 3, None, 3, None, 2], True),
    ([3], [4], False),
    ([3, 0, 2, None, 1], [3, 2, 0, None, None, None, 1], False),
    ([2], [3], False),
    ([0], [0], True),
    ([2, None, 1, 2, None, 2], [2, None, 1, 2, None, 2], True),
    ([1, 1, 2, None, 0, None, None, None, 0, 0], [1, 1, 2, None, 0, None, None, None, 0], False),
    ([0, 1], [0, 2], False),
    ([0, 3, None, None, 2, 2, None, None, 1, None, 0, 1], [0, 3, None, None, 2, 2, None, None, 1, None, 0, 1], True),
    ([0, 3, None, 0, None, None, 1, None, 1, None, 2, None, 1], [0, 3, None, 0, None, None, 1, None, 1, None, 2, None, 1, 0], False),
]

SPEED = []
