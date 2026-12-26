# More tests for 66. Plus One
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([0], [1]),
    ([1, 0, 9], [1, 1, 0]),
    ([9, 9], [1, 0, 0]),
    ([1, 9], [2, 0]),
    ([8, 9, 9], [9, 0, 0]),
    ([9, 8, 9], [9, 9, 0]),
    ([9, 8], [9, 9]),
    ([1], [2]),
    ([7], [8]),
    ([8, 5], [8, 6]),
    ([6, 9, 9, 9, 5], [6, 9, 9, 9, 6]),
    ([1, 6, 9, 5, 7, 0], [1, 6, 9, 5, 7, 1]),
    ([3, 9, 0, 8, 9], [3, 9, 0, 9, 0]),
    ([7, 5], [7, 6]),
    ([6], [7]),
    ([9, 9, 0, 3, 0, 7], [9, 9, 0, 3, 0, 8]),
    ([2, 9], [3, 0]),
    ([5], [6]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ([9] * 100,),
     lambda: [1] + [0] * 100),
]
