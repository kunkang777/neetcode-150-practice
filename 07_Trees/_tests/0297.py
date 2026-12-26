# More tests for 297. Serialize and Deserialize Binary Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1, 2], [1, 2]),
    ([1, None, 2], [1, None, 2]),
    ([1, 2, 3], [1, 2, 3]),
    ([1, 2, None, 3], [1, 2, None, 3]),
    ([1, None, 2, None, 3], [1, None, 2, None, 3]),
    ([0], [0]),
    ([-1, -2, -3], [-1, -2, -3]),
    ([1, 1, 1, None, 1], [1, 1, 1, None, 1]),
    ([10, -20, None, 30], [10, -20, None, 30]),
    ([1, 2, 3, None, None, 4, 5, 6, 7], [1, 2, 3, None, None, 4, 5, 6, 7]),
    ([1000, -1000], [1000, -1000]),
    ([5, None, -2, None, 4, None, -5], [5, None, -2, None, 4, None, -5]),
    ([-14, -4, -4, None, None, None, 12, -7], [-14, -4, -4, None, None, None, 12, -7]),
    ([-10, -13, -9, None, None, 15, -5, None, None, -6, None, None, -12], [-10, -13, -9, None, None, 15, -5, None, None, -6, None, None, -12]),
    ([-11, 7, -14, None, None, -12], [-11, 7, -14, None, None, -12]),
    ([8, 10, -1, 0, -4, None, None, None, None, -1, None, -13], [8, 10, -1, 0, -4, None, None, None, None, -1, None, -13]),
    ([10, None, 12], [10, None, 12]),
    ([-2, None, -8, None, -6, None, 5, 13, None, 15], [-2, None, -8, None, -6, None, 5, 13, None, 15]),
    ([5, -3, None, -9, None, None, -6, 1, None, None, 12, None, 8, None, -13], [5, -3, None, -9, None, None, -6, 1, None, None, 12, None, 8, None, -13]),
    ([-5, 4], [-5, 4]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (list(range(5000)),),
     lambda: list(range(5000))),
]
