# More tests for 217. Contains Duplicate
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], False),
    ([1, 1], True),
    ([0, 0], True),
    ([-1, 1], False),
    ([1, 2, 3, 4, 5, 1], True),
    ([1000000000, -1000000000], False),
    ([1, 2, 2, 3], True),
    ([-5, -5], True),
    ([-9], False),
    ([-9, -2, -2, 6, -9, 5], True),
    ([-7, 6, 7, -2, -2, -8, -5, 1, -3], True),
    ([6, 7, 6, 2, 4, -8, -1, -5, 9], True),
    ([-9, 1, 1, 7, 1, 8, 5], True),
    ([-6, -5, 5, 0, 7, 8, 5], True),
    ([6, -6, -8, -5, -6, -8], True),
    ([-7, 0, -1, -9, -4, 4, -5, -8], False),
    ([1, -5, 1, 6, 0], True),
    ([-4, 3, 3, 5, 4], True),
    ([5, -9, -2, -9, 3], True),
    ([2, 9, 3], False),
    ([-4, 0, -3, 4, -7, 6, 5], False),
    ([-8, 9, -9, -1, 0, 4, -4, 0, 3], True),
    ([4, 9, 1, -8], False),
    ([5], False),
    ([-2, -3, 0, -7, 0], True),
    ([7, 0, 9, -6, 5, -5, 5], True),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (list(range(100000)),),
     lambda: False),
    (lambda: (list(range(99999)) + [0],),
     lambda: True),
]
