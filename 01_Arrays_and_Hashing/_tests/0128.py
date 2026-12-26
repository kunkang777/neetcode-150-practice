# More tests for 128. Longest Consecutive Sequence
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([0], 1),
    ([1, 1], 1),
    ([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6], 7),
    ([5, 5, 5], 1),
    ([10, 30, 20], 1),
    ([-2, -1, 0, 1], 4),
    ([2, 1], 2),
    ([0, -1], 2),
    ([6, 1, -3, 3, -1, 7, 2], 3),
    ([-4, 8, -3, 0, -2, 6, -1], 5),
    ([-1, 3], 1),
    ([-1], 1),
    ([1, 3, 6, -1, 8, 3], 1),
    ([-1, 0, -4, 3, 3, -2, -4, 7, 7, -3], 5),
    ([1, -4, 3], 1),
    ([7, 1, -3, -4], 2),
    ([-3, 2, 8, 4, -3, 4], 1),
    ([0, 4], 1),
    ([3], 1),
    ([1, 4, 3, 2, 5, 1, 6, -2, -2], 6),
    ([-4], 1),
    ([5, -3, 8, 2, 4, 4], 2),
    ([5, -1, 0, 6, 6, -3, 1, 7, 6], 3),
    ([-3, 3, 8, -1], 1),
    ([6, 3, 8, -1], 1),
    ([0, -3, -1], 2),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (shuffled(range(100000), 1),),
     lambda: 100000),
    (lambda: ([0] * 50000 + list(range(50000)),),
     lambda: 50000),
]
