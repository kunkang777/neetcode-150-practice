# More tests for 98. Validate Binary Search Tree
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], True),
    ([1, 1], False),
    ([1, None, 1], False),
    ([147483647], True),
    ([0, None, -1], False),
    ([0, -1], True),
    ([3, 1, 5, 0, 2, 4, 6], True),
    ([32, 26, 47, 19, None, None, 56, None, 27], False),
    ([10, 5, 15, None, None, 6, 20], False),
    ([3, None, 30, 10, None, None, 15, None, 45], False),
    ([5, 1, 8, None, 6], False),
    ([-1000000000], True),
    ([1000000000, -1000000000], True),
    ([-9], True),
    ([9, None, 9], False),
    ([16, -2, None, -4, 12, -5, None, 10, None, None, None, 9], True),
    ([6, 0, 8, None, None, None, 18, 10, 19, None, 16], True),
    ([4, -2, 17, None, None, None, 17], False),
    ([16, 8, 19, 11, 14], False),
    ([2, 0], True),
    ([18, None, 19, 18, None, 4, None, None, 9, None, 13], False),
    ([15, 8, 19, 2, None, None, None, -4, 6], True),
    ([16, -2, None, -5, 1, None, None, None, 3, None, 4, None, 9], True),
    ([13, 4, 18, -8, None, None, None, None, -1, -5, None, None, 1], False),
    ([3, None, 15, 13, 13, 11, None, None, None, 6], False),
    ([-5, None, -2, None, 19, -2], False),
]

SPEED = []
