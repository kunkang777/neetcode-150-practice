# More tests for 206. Reverse Linked List
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], [1]),
    ([1, 1, 2], [2, 1, 1]),
    ([1, 2, 3], [3, 2, 1]),
    ([0, 0], [0, 0]),
    ([9, 9], [9, 9]),
    ([0, 7, -4, -4, -4, 6], [6, -4, -4, -4, 7, 0]),
    ([-3, -4, -8, 5], [5, -8, -4, -3]),
    ([-2, -1, -2, -1, -9, -5, -5], [-5, -5, -9, -1, -2, -1, -2]),
    ([-8, 2, 6, -1, -2, 5, 6, -5], [-5, 6, 5, -2, -1, 6, 2, -8]),
    ([-7, -3, -4, 1, 6, 7, 0, -6], [-6, 0, 7, 6, 1, -4, -3, -7]),
    ([7, 9, -6, -2], [-2, -6, 9, 7]),
    ([-6, 9], [9, -6]),
    ([6], [6]),
    ([-3, -5, 4, -1, -5, 8, -6, -7], [-7, -6, 8, -5, -1, 4, -5, -3]),
    ([7, 1], [1, 7]),
    ([-4, 5, -6, -1], [-1, -6, 5, -4]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (list(range(1000)),),
     lambda: list(range(999, -1, -1))),
]
