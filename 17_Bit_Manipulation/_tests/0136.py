# More tests for 136. Single Number
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([0, 1, 0], 1),
    ([-1, 2, 2], -1),
    ([2, 2, 0], 0),
    ([3, 3, 7, 7, 10, 11, 11], 10),
    ([-1, -1, -2], -2),
    ([30000, 5, 5], 30000),
    ([-8, -2, -2, 7, -8], 7),
    ([-8, -6, -6], -8),
    ([1, -4, 1], -4),
    ([-6, -7, 8, -7, 8, -6, -5], -5),
    ([3, -7, 3, 9, 9], -7),
    ([-6, -2, 1, -2, -6], 1),
    ([5], 5),
    ([-1, -7, 0, 3, 0, -1, 3], -7),
    ([3, -4, -4, 3, -9], -9),
    ([4, -4, 4, 8, -4], 8),
    ([-8, -8, -7], -7),
    ([7, 7, 4], 4),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (list(range(15000)) * 2 + [20000],),
     lambda: 20000),
]
