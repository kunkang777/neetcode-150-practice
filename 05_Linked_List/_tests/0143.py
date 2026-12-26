# More tests for 143. Reorder List
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1, 2, 3], [1, 3, 2]),
    ([1, 2, 3, 4, 5, 6], [1, 6, 2, 5, 3, 4]),
    ([1, 2, 3, 4, 5, 6, 7], [1, 7, 2, 6, 3, 5, 4]),
    ([1, 1, 2, 2], [1, 2, 1, 2]),
    ([7, 7, 7], [7, 7, 7]),
    ([1, 8, 9, 8, 9, 3], [1, 3, 8, 9, 9, 8]),
    ([4], [4]),
    ([9, 4, 4, 7, 1], [9, 1, 4, 7, 4]),
    ([6, 7, 6, 4, 1, 1, 9, 7, 8, 8], [6, 8, 7, 8, 6, 7, 4, 9, 1, 1]),
    ([6, 2, 3, 9, 4, 2], [6, 2, 2, 4, 3, 9]),
    ([3, 3], [3, 3]),
    ([9, 4, 6, 5, 9, 4], [9, 4, 4, 9, 6, 5]),
    ([3, 1, 2], [3, 2, 1]),
    ([3, 2, 6, 6], [3, 6, 2, 6]),
    ([9, 4, 8, 3, 7], [9, 7, 4, 3, 8]),
    ([9, 1, 9, 3, 9], [9, 9, 1, 3, 9]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (list(range(1, 1001)),),
     lambda: [x for i in range(500) for x in (i + 1, 1000 - i)]),
]
