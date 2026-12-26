# More tests for 621. Task Scheduler
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['A'], 0, 1),
    (['A'], 2, 1),
    (['A', 'A'], 3, 5),
    (['A', 'B'], 2, 2),
    (['A', 'A', 'A', 'A', 'A', 'A', 'B', 'C', 'D', 'E', 'F', 'G'], 2, 16),
    (['A', 'A', 'B', 'B'], 1, 4),
    (['A', 'A', 'A', 'B', 'B', 'B', 'C', 'C', 'C'], 2, 9),
    (['A', 'A', 'B', 'B', 'C'], 2, 5),
    (['A', 'A', 'A', 'B', 'B', 'B', 'C', 'C', 'C', 'D', 'D', 'E'], 2, 12),
    (['A', 'B', 'C', 'A'], 0, 4),
    (['A', 'A', 'A'], 1, 5),
    (['A', 'C', 'A'], 3, 5),
    (['A', 'B', 'A', 'D', 'B', 'D', 'B', 'D'], 4, 12),
    (['A', 'A', 'A', 'A', 'A', 'D', 'B'], 1, 9),
    (['D', 'A', 'B', 'C', 'B', 'B'], 2, 7),
    (['A', 'A', 'A', 'C', 'B', 'B', 'A', 'D'], 4, 16),
    (['A', 'A', 'B', 'C', 'A', 'C', 'A', 'B', 'B', 'A'], 2, 13),
    (['A'], 1, 1),
    (['C', 'B', 'A', 'D', 'B', 'B', 'B', 'C', 'A', 'B'], 0, 10),
    (['A', 'A', 'B', 'A', 'A', 'A', 'A', 'A'], 3, 25),
    (['A', 'B', 'A', 'A', 'A', 'B', 'A', 'A', 'A'], 2, 19),
    (['A', 'A'], 1, 3),
    (['A', 'A', 'A', 'C'], 2, 7),
    (['B', 'D', 'A', 'C', 'C', 'A', 'D', 'A', 'A', 'D'], 0, 10),
    (['C'], 1, 1),
    (['A', 'B', 'B', 'A', 'A', 'A', 'A'], 0, 7),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (['A'] * 5000 + ['B'] * 5000, 100),
     lambda: 504901),
]
