# More tests for 105. Construct Binary Tree From Preorder and Inorder Traversal
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], [1], [1]),
    ([1, 2], [1, 2], [1, None, 2]),
    ([1, 2, 3], [3, 2, 1], [1, 2, None, 3]),
    ([1, 2, 3], [1, 2, 3], [1, None, 2, None, 3]),
    ([1, 2, 3], [2, 1, 3], [1, 2, 3]),
    ([1, 2, 3], [2, 3, 1], [1, 2, None, None, 3]),
    ([1, 2, 3], [1, 3, 2], [1, None, 2, 3]),
    ([18, -7, 9, -3, -5, 4, 6], [9, -7, -5, 4, 6, -3, 18], [18, -7, None, 9, -3, None, None, -5, None, None, 4, None, 6]),
    ([3, 7, 17], [7, 17, 3], [3, 7, None, None, 17]),
    ([2, 7, 5, -7, 16, 1, -4], [7, 5, 2, -7, 1, -4, 16], [2, 7, -7, None, 5, None, 16, None, None, 1, None, None, -4]),
    ([0, 14, 2, 4, -6, 3], [2, 14, 0, -6, 3, 4], [0, 14, 4, 2, None, -6, None, None, None, None, 3]),
    ([5, 19, 14, 2, -3, 0, 12], [19, 2, 14, 0, 12, -3, 5], [5, 19, None, None, 14, 2, -3, None, None, 0, None, None, 12]),
    ([-4, 15, 8, 2, 1, 14, 0, 16], [8, 2, 15, 1, -4, 14, 0, 16], [-4, 15, 14, 8, 1, None, 0, None, 2, None, None, None, 16]),
    ([-7, -6, 2, 7], [-6, -7, 2, 7], [-7, -6, 2, None, None, None, 7]),
    ([-2, 10], [10, -2], [-2, 10]),
    ([2, -9, -1, 16], [-9, 2, -1, 16], [2, -9, -1, None, None, None, 16]),
    ([-2, -8, 18, 9, 8, 15], [-8, 18, -2, 9, 15, 8], [-2, -8, 9, None, 18, None, 8, None, None, 15]),
    ([0, 9], [0, 9], [0, None, 9]),
    ([-4, 9, 19, 10], [19, 9, -4, 10], [-4, 9, 10, 19]),
    ([18, 9, -7, -1, 7, 5, -2], [9, -7, -1, 18, 7, -2, 5], [18, 9, 7, None, -7, None, 5, None, -1, -2]),
    ([11, -1, 15], [11, -1, 15], [11, None, -1, None, 15]),
    ([-6, 10, 14, 19, 8, 7, 13, -1], [14, 19, 10, 13, 7, -1, 8, -6], [-6, 10, None, 14, 8, None, 19, 7, None, None, None, 13, -1]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (list(range(2000)), list(range(2000))),
     lambda: [0] + [x for i in range(1, 2000) for x in (None, i)]),
]
