# More tests for 268. Missing Number
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], 0),
    ([1, 0], 2),
    ([1, 2], 0),
    ([0, 2], 1),
    ([1, 2, 3], 0),
    ([0, 1, 2, 3], 4),
    ([3, 1, 2, 0], 4),
    ([2, 1, 3, 0], 4),
    ([5, 0, 3, 1, 2], 4),
    ([5, 2, 4, 0, 3], 1),
    ([1, 3, 4, 0], 2),
    ([3, 2, 0, 4, 1], 5),
    ([4, 6, 3, 1, 0, 8, 5, 7], 2),
    ([3, 2, 1], 0),
    ([5, 2, 0, 1, 8, 4, 6, 7], 3),
    ([3, 4, 2, 0, 1], 5),
    ([0, 1, 2, 3, 5], 4),
    ([4, 0, 3, 6, 1, 5, 2], 7),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (list(range(10000)),),
     lambda: 10000),
    (lambda: (shuffled(list(range(5000)) + list(range(5001, 10001)), 20),),
     lambda: 5000),
]
