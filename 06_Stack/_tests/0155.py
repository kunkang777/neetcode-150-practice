# More tests for 155. Min Stack
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['MinStack', 'push', 'push', 'getMin', 'pop', 'getMin'], [[], [0], [0], [], [], []], [None, None, None, 0, None, 0]),
    (['MinStack', 'push', 'push', 'push', 'pop', 'getMin', 'top'], [[], [2], [1], [3], [], [], []], [None, None, None, None, None, 1, 1]),
    (['MinStack', 'push', 'push', 'push', 'push', 'pop', 'getMin', 'pop', 'getMin', 'pop', 'getMin'], [[], [2], [0], [3], [0], [], [], [], [], [], []], [None, None, None, None, None, None, 0, None, 0, None, 2]),
    (['MinStack', 'push', 'top', 'getMin'], [[], [-2147483648], [], []], [None, None, -2147483648, -2147483648]),
    (['MinStack', 'push', 'pop', 'push', 'getMin'], [[], [1], [], [5], []], [None, None, None, None, 5]),
    (['MinStack', 'push', 'push', 'top', 'getMin'], [[], [2147483647], [-2147483648], [], []], [None, None, None, -2147483648, -2147483648]),
    (['MinStack', 'push', 'pop', 'push', 'pop', 'push', 'push', 'getMin', 'pop', 'top', 'getMin'], [[], [1], [], [0], [], [-2], [2], [], [], [], []], [None, None, None, None, None, None, None, -2, None, -2, -2]),
    (['MinStack', 'push', 'push', 'push', 'push', 'getMin', 'pop', 'push'], [[], [0], [3], [-2], [3], [], [], [-1]], [None, None, None, None, None, -2, None, None]),
    (['MinStack', 'push', 'push', 'push', 'push', 'pop', 'pop', 'top', 'push', 'getMin', 'top', 'push', 'push', 'pop'], [[], [-3], [0], [0], [2], [], [], [], [-1], [], [], [1], [-2], []], [None, None, None, None, None, None, None, 0, None, -3, -1, None, None, None]),
    (['MinStack', 'push', 'getMin', 'top', 'top', 'push', 'push', 'push', 'top', 'push', 'getMin', 'top', 'top', 'push'], [[], [1], [], [], [], [2], [3], [3], [], [0], [], [], [], [-1]], [None, None, 1, 1, 1, None, None, None, 3, None, 0, 0, 0, None]),
    (['MinStack', 'push', 'top', 'push', 'getMin', 'getMin', 'getMin'], [[], [-1], [], [2], [], [], []], [None, None, -1, None, -1, -1, -1]),
    (['MinStack', 'push', 'push', 'getMin', 'push', 'pop', 'push', 'pop'], [[], [-2], [1], [], [-2], [], [1], []], [None, None, None, -2, None, None, None, None]),
    (['MinStack', 'push', 'pop', 'push', 'getMin', 'push'], [[], [3], [], [-1], [], [-2]], [None, None, None, None, -1, None]),
    (['MinStack', 'push', 'push', 'top', 'push', 'push', 'top', 'pop', 'push', 'pop', 'top', 'pop', 'push', 'push'], [[], [-3], [-3], [], [1], [-2], [], [], [0], [], [], [], [-3], [-1]], [None, None, None, -3, None, None, -2, None, None, None, 1, None, None, None]),
    (['MinStack', 'push', 'getMin', 'pop', 'push', 'top', 'top', 'getMin', 'push', 'push', 'getMin'], [[], [-2], [], [], [3], [], [], [], [-3], [-2], []], [None, None, -2, None, None, 3, 3, 3, None, None, -3]),
    (['MinStack', 'push', 'pop', 'push', 'pop', 'push', 'pop', 'push', 'pop', 'push', 'push'], [[], [3], [], [0], [], [-3], [], [2], [], [3], [0]], [None, None, None, None, None, None, None, None, None, None, None]),
    (['MinStack', 'push', 'push', 'getMin', 'top', 'pop', 'push', 'push'], [[], [3], [3], [], [], [], [-1], [2]], [None, None, None, 3, 3, None, None, None]),
    (['MinStack', 'push', 'push', 'push', 'push', 'getMin', 'getMin'], [[], [-3], [0], [0], [-2], [], []], [None, None, None, None, None, -3, -3]),
    (['MinStack', 'push', 'top', 'push', 'getMin', 'top', 'push', 'pop'], [[], [3], [], [-3], [], [], [3], []], [None, None, 3, None, -3, -3, None, None]),
    (['MinStack', 'push', 'push', 'push', 'pop', 'pop', 'push', 'push', 'getMin', 'pop', 'pop', 'top', 'top'], [[], [-3], [0], [1], [], [], [0], [1], [], [], [], [], []], [None, None, None, None, None, None, None, None, -3, None, None, -3, -3]),
    (['MinStack', 'push', 'push', 'pop', 'push', 'getMin', 'getMin', 'pop', 'top', 'getMin', 'push', 'pop', 'getMin'], [[], [3], [2], [], [1], [], [], [], [], [], [-3], [], []], [None, None, None, None, None, 1, 1, None, 3, 3, None, None, 3]),
    (['MinStack', 'push', 'pop', 'push', 'push', 'push', 'push', 'getMin'], [[], [-1], [], [1], [0], [-3], [1], []], [None, None, None, None, None, None, None, -3]),
    (['MinStack', 'push', 'top', 'push', 'getMin', 'getMin', 'getMin', 'push', 'push'], [[], [-1], [], [-3], [], [], [], [0], [3]], [None, None, -1, None, -3, -3, -3, None, None]),
    (['MinStack', 'push', 'push', 'push', 'top', 'getMin', 'pop', 'getMin', 'top', 'top'], [[], [3], [2], [-3], [], [], [], [], [], []], [None, None, None, None, -3, -3, None, 2, 2, 2]),
    (['MinStack', 'push', 'top', 'push', 'getMin', 'pop', 'pop', 'push', 'pop', 'push', 'push', 'push'], [[], [-3], [], [-3], [], [], [], [-1], [], [-3], [-2], [-1]], [None, None, -3, None, -3, None, None, None, None, None, None, None]),
    (['MinStack', 'push', 'top', 'push', 'top', 'push', 'push', 'push', 'push', 'pop', 'getMin', 'push', 'top', 'push', 'getMin'], [[], [2], [], [3], [], [3], [-3], [-1], [-1], [], [], [0], [], [-1], []], [None, None, 2, None, 3, None, None, None, None, None, -3, None, 0, None, -3]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (['MinStack'] + ['push'] * 30000 + ['getMin'] * 30000, [[]] + [[-i] for i in range(30000)] + [[]] * 30000),
     lambda: [None] * 30001 + [-29999] * 30000),
]
