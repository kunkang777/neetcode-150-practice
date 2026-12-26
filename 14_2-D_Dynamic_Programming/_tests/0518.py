# More tests for 518. Coin Change II
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (0, [1], 1),
    (1, [1], 1),
    (1, [2], 0),
    (5, [5], 1),
    (4, [1, 2, 3], 4),
    (7, [2, 3], 1),
    (10, [2, 5, 3, 6], 5),
    (4, [4, 1], 2),
    (6, [4, 5], 0),
    (100, [1, 5, 10, 25, 50], 292),
    (15, [5, 3, 1, 7], 19),
    (0, [8, 5, 2, 4], 1),
    (6, [8, 5], 0),
    (12, [7, 2, 6], 3),
    (4, [3, 6, 1], 2),
    (0, [1, 3], 1),
    (6, [3, 1, 2], 7),
    (2, [8, 3], 0),
    (6, [1, 5, 2], 5),
    (6, [8, 7], 0),
    (12, [5, 6], 1),
    (8, [7, 5, 1], 3),
    (4, [8], 0),
    (11, [3], 0),
    (16, [8, 4], 3),
    (13, [4, 5, 8], 2),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (500, [3, 5, 7, 8, 9, 10, 11]),
     lambda: 35502874),
]
