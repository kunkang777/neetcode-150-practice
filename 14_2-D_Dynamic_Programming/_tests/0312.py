# More tests for 312. Burst Balloons
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([1], 1),
    ([0], 0),
    ([0, 0], 0),
    ([2, 3], 9),
    ([1, 2, 3], 12),
    ([9, 76, 64, 21], 116718),
    ([7, 9, 8, 0, 7, 1, 3, 5, 5, 2, 3], 1654),
    ([1, 0, 5], 10),
    ([3, 1, 5], 35),
    ([100, 100, 100], 1010100),
    ([0, 5], 5),
    ([9, 3], 36),
    ([7, 6], 49),
    ([0, 8], 8),
    ([1, 3, 1, 5, 9], 195),
    ([4, 5, 9, 0, 0], 225),
    ([9, 6], 63),
    ([3, 8, 2, 0, 1], 60),
    ([8], 8),
    ([9, 4], 45),
    ([3, 4, 5], 80),
    ([4, 2, 9, 7, 6, 5], 925),
    ([1, 5, 2, 3, 1, 8], 230),
    ([3], 3),
    ([8, 8, 3, 6, 1, 7], 1034),
    ([4, 3, 0, 6, 6, 0], 246),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (ints(70, 0, 100, 15),),
     lambda: 26219929),
]
