# More tests for 191. Number of 1 Bits
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (1, 1),
    (2, 1),
    (3, 2),
    (7, 3),
    (8, 1),
    (255, 8),
    (1431655765, 16),
    (2147483645, 30),
    (2147483647, 31),
    (2147483648, 1),
    (4294967295, 32),
    (1023, 10),
    (3692336, 10),
    (2547384511, 17),
    (2717, 7),
    (492837251, 12),
    (46642988, 15),
    (2106880009, 14),
    (494, 7),
    (3999045334, 19),
]

SPEED = []
