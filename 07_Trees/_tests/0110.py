# More tests for 110. Balanced Binary Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], True),
    ([1, 2], True),
    ([1, None, 2], True),
    ([1, 2, 3], True),
    ([1, 2, None, 3], False),
    ([1, None, 2, None, 3], False),
    ([1, 2, 2, 3, None, None, 3, 4, None, None, 4], False),
    ([1, 2, 3, 4, 5, 6, None, 8], True),
    ([1, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, None, None, None, None, 5, 5], False),
    ([-9, -4, 8, -3, 1, None, None, 0, None, None, None, 0, None, 3], False),
    ([-1], True),
    ([5, -8, -3, 0, -8, -1, 3, None, None, None, None, None, 7, 7, -7], True),
    ([8, -7, 7], True),
    ([8, -7, -1, 8, None, None, 7], True),
    ([-7, 7, -2, 3, None, -4, -1, None, None, None, -8, None, None, None, -8], False),
    ([6, -1], True),
    ([-7, 2, -6, 4, None, -7], True),
    ([7, 9, -1, None, None, -8], True),
    ([9, -5, 4, 0, 5, 8, None, None, None, None, None, -3, None, 7], False),
    ([-5, None, -6, None, 2], False),
    ([-3, -2, 4, 8, None, -8, 1, None, None, None, -9, None, None, 4, -9], False),
    ([7, None, 3, None, -7], False),
    ([-9, -9, 7, 3, 3, 4, -5, None, None, None, 8, None, None, -7], True),
    ([8, -1, None, -6, None, -8], False),
    ([-6, 3, 0, None, -7, 7, None, 0], False),
    ([-3, -1, 4, -3, 3, -6, None, None, 5], True),
]

SPEED = []
