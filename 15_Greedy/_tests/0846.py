# More tests for 846. Hand of Straights
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], 1, True),
    ([1, 2, 3], 1, True),
    ([1, 2, 3, 4, 5, 6], 2, True),
    ([1, 1, 2, 2, 3, 3], 3, True),
    ([1, 1, 1], 3, False),
    ([8, 10, 12], 3, False),
    ([1, 2, 3, 3, 4, 4, 5, 6], 4, True),
    ([1, 2, 4, 5], 2, True),
    ([1, 2, 3, 5], 2, False),
    ([5, 1], 1, True),
    ([1, 2, 2, 3], 2, True),
    ([0, 0], 2, False),
    ([3, 4, 1, 2], 4, True),
    ([5, 6, 7, 5, 8, 7, 6, 8], 4, True),
    ([5, 3, 4], 3, True),
    ([5, 6, 7, 1, 2, 7, 1, 4, 4, 3, 4, 5, 6], 4, False),
    ([2, 1, 4, 5, 3, 3, 2, 4, 5, 2, 4, 5], 4, False),
    ([2, 3], 2, True),
    ([2, 4, 6, 7], 2, False),
    ([7, 8, 6, 6, 7, 5], 3, True),
    ([2, 0], 2, False),
    ([4, 6, 7, 6, 8, 4, 5, 3, 5], 3, True),
    ([6, 2], 1, True),
    ([5, 5, 7, 8, 4, 5, 6, 2, 6, 3, 7, 4], 4, True),
    ([4, 6, 8], 3, False),
    ([4, 3, 3, 5], 2, False),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (shuffled(list(range(1000)) * 10, 18), 100),
     lambda: True),
]
