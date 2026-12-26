# More tests for 572. Subtree of Another Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], [1], True),
    ([1], [2], False),
    ([12], [2], False),
    ([3, 4, 5, 1, None, 2], [3, 1, 2], False),
    ([1, 2, 3], [1, 2], False),
    ([1, None, 1, None, 1, 2], [1, None, 1, 2], True),
    ([1, 2], [1, 2, 3], False),
    ([4, 5], [4, None, 5], False),
    ([2, 22], [2], False),
    ([1, 1, 1], [1, 1], False),
    ([1, 1, 0], [0, 0], False),
    ([1, 2, 2, 2, 1, 2, None, None, 2, None, 2], [2], True),
    ([2], [2], True),
    ([0, 1, None, 2, 2, None, None, 2, None, None, 0, None, 1], [0, None, 1], True),
    ([1, 1, None, 1], [1, 1, None, 1], True),
    ([2], [3], False),
    ([0, 2, 1, 1, None, None, None, None, 2], [3], False),
    ([1, 2, 2, 2, None, 2], [2, 2, None, 0], False),
    ([1, 1, 1, None, None, 0, None, 2, None, 0, None, 1, None, None, 0], [1, 1, None, None, 0], False),
    ([0, 0, 1, 0, 1, None, 0, None, None, None, None, None, 1, None, 2, 2], [1, None, 0, None, 1, None, 2, 2], True),
    ([0, 1, 1, None, 0, None, 1], [0], True),
    ([2, 1, 0, 1, 2, None, None, 1], [2, 1, 0, None, 2], False),
    ([0, None, 1, 2, None, None, 0], [0, None, 1, 2, None, None, 0], True),
    ([0], [0], True),
    ([1, 1, 0, None, 2, None, None, 1], [1, None, 2, 1], True),
    ([0, 2, 0, None, 1, None, None, 2, None, None, 2], [2, 2], False),
]

SPEED = []
