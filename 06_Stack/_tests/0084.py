# More tests for 84. Largest Rectangle in Histogram
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([0], 0),
    ([1, 1], 2),
    ([4, 2, 0, 3, 2, 5], 6),
    ([0, 9], 9),
    ([5, 4, 1, 2], 8),
    ([6, 7, 5, 2, 4, 5, 9, 3], 16),
    ([3, 6, 5, 7, 4, 8, 1, 0], 20),
    ([1, 2, 3, 4, 5], 9),
    ([5, 4, 3, 2, 1], 9),
    ([0, 0], 0),
    ([1, 0], 1),
    ([4, 3, 1, 1, 0, 0], 6),
    ([6, 3], 6),
    ([0, 7, 0, 0, 6, 6, 0, 2, 1], 12),
    ([6, 6, 4, 4, 4, 0], 20),
    ([4, 1, 6, 3, 1, 0, 4], 6),
    ([4, 5, 6, 5], 16),
    ([3, 0], 3),
    ([4], 4),
    ([2, 0, 5, 0, 5, 0, 4, 6, 3], 9),
    ([6, 7, 7], 18),
    ([2, 5, 2, 5, 2, 5, 4, 4], 16),
    ([2, 3, 2, 3], 8),
    ([1, 4, 5, 0, 4, 2, 7], 8),
    ([5, 0, 1, 6, 3, 0, 5, 7], 10),
    ([0, 0, 7, 4], 8),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ([i // 10 for i in range(100000)],),
     lambda: 250000000),
    (lambda: ([10000 - i // 10 for i in range(100000)],),
     lambda: 250050000),
]
