# More tests for 416. Partition Equal Subset Sum
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], False),
    ([1, 1], True),
    ([1, 2, 5], False),
    ([2, 2, 1, 1], True),
    ([3, 3, 3, 4, 5], True),
    ([50], False),
    ([2, 2, 3, 5], False),
    ([1, 3, 4, 4], False),
    ([1, 2, 3, 4], True),
    ([14, 9, 8, 4, 3, 2], True),
    ([1, 1, 1, 1], True),
    ([4, 4, 4], False),
    ([6, 2], False),
    ([5, 5], True),
    ([2, 1], False),
    ([5, 9, 1, 1], False),
    ([3, 8, 4, 7, 6, 8, 2], True),
    ([8, 1, 7, 7, 4, 3], True),
    ([4, 8, 3, 5, 6, 6, 2], True),
    ([9], False),
    ([1, 3], False),
    ([3], False),
    ([1, 9], False),
    ([2, 6, 7, 3], True),
    ([2, 5, 4, 3, 3, 3], True),
    ([9, 3], False),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ([6] * 99,),
     lambda: False),
]
