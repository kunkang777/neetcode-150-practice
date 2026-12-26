# More tests for 121. Best Time to Buy and Sell Stock
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], 0),
    ([2, 1], 0),
    ([3, 2, 6, 5, 0, 3], 4),
    ([1, 1, 1], 0),
    ([2, 1, 2, 1, 0, 1, 2], 2),
    ([5, 0], 0),
    ([0, 0, 9], 9),
    ([3, 7, 4, 6], 4),
    ([7, 3, 5, 3, 7, 2, 6], 4),
    ([6, 9, 3, 0, 9, 1], 9),
    ([0, 8, 4, 4], 8),
    ([5], 0),
    ([3], 0),
    ([5, 1, 9, 8, 8, 2], 8),
    ([0, 1, 0], 1),
    ([9, 6], 0),
    ([9, 7, 7, 4, 6, 2], 2),
    ([9, 1, 4, 7, 8, 9, 9], 8),
    ([8, 6, 7, 1, 7, 4, 9, 1, 0], 8),
    ([4, 1, 4, 3], 3),
    ([3, 2, 6, 0], 4),
    ([4, 2, 4], 2),
    ([5, 4, 9, 9, 8, 9], 5),
    ([3, 3, 9, 4, 6], 6),
    ([7, 0, 3, 5, 0, 2], 5),
    ([7, 2, 4], 2),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ([10000 - i // 10 for i in range(100000)],),
     lambda: 0),
    (lambda: (ints(100000, 0, 10000, 3),),
     lambda: 10000),
]
