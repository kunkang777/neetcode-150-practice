# More tests for 19. Remove Nth Node From End of List
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1, 2, 3], 3, [2, 3]),
    ([1, 1, 1], 2, [1, 1]),
    ([1, 2, 3], 1, [1, 2]),
    ([1, 2, 3], 2, [1, 3]),
    ([5, 5, 5, 6], 4, [5, 5, 6]),
    ([4, 1, 5], 2, [4, 5]),
    ([4], 1, []),
    ([9], 1, []),
    ([9, 8, 2, 9, 8, 0], 2, [9, 8, 2, 9, 0]),
    ([6, 4, 1], 3, [4, 1]),
    ([8], 1, []),
    ([9, 7, 6, 1, 7, 3], 3, [9, 7, 6, 7, 3]),
    ([7], 1, []),
    ([0, 1, 2, 3, 5, 6, 3, 2], 3, [0, 1, 2, 3, 5, 3, 2]),
    ([4, 2, 1, 4, 8], 2, [4, 2, 1, 8]),
    ([1, 2, 9, 8], 2, [1, 2, 8]),
    ([2, 2, 9, 5, 7], 2, [2, 2, 9, 7]),
    ([1, 8, 3, 2, 1, 2, 0], 6, [1, 3, 2, 1, 2, 0]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (list(range(30)), 30),
     lambda: list(range(1, 30))),
]
