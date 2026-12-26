# More tests for 79. Word Search
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([['a']], 'b', False),
    ([['a']], 'aa', False),
    ([['a', 'a']], 'aaa', False),
    ([['a', 'b'], ['c', 'd']], 'abdc', True),
    ([['a', 'b'], ['c', 'd']], 'abcd', False),
    ([['a', 'b']], 'ba', True),
    ([['C', 'A', 'A'], ['A', 'A', 'A'], ['B', 'C', 'D']], 'AAB', True),
    ([['A', 'B', 'C', 'E'], ['S', 'F', 'E', 'S'], ['A', 'D', 'E', 'E']], 'ABCESEEEFS', True),
    ([['a'], ['b'], ['c']], 'cba', True),
    ([['a', 'A']], 'aa', False),
    ([['A', 'B', 'B', 'B'], ['A', 'A', 'B', 'A'], ['A', 'B', 'B', 'A']], 'CC', False),
    ([['A'], ['A']], 'AA', True),
    ([['B', 'B', 'A', 'A'], ['A', 'A', 'A', 'B'], ['B', 'A', 'A', 'B']], 'A', True),
    ([['C', 'C', 'A'], ['B', 'B', 'B']], 'CCC', False),
    ([['B', 'B', 'B', 'A'], ['B', 'B', 'B', 'B'], ['B', 'A', 'B', 'A']], 'BA', True),
    ([['A', 'B'], ['A', 'A']], 'BABAAAA', False),
    ([['A'], ['A'], ['B']], 'AB', True),
    ([['A', 'B'], ['A', 'C'], ['C', 'C']], 'BCA', True),
    ([['A', 'B'], ['C', 'A'], ['C', 'C']], 'BACCC', True),
    ([['A', 'C', 'B']], 'CA', True),
    ([['A', 'B', 'C'], ['C', 'B', 'A'], ['C', 'C', 'B']], 'C', True),
    ([['B', 'C', 'A']], 'BCBCBCAC', False),
    ([['A', 'C', 'C', 'C'], ['C', 'B', 'C', 'A']], 'A', True),
    ([['C', 'C', 'A', 'A'], ['C', 'B', 'A', 'A'], ['B', 'C', 'C', 'C']], 'CBCCCB', True),
    ([['B', 'A', 'B']], 'BB', False),
    ([['B', 'A', 'B', 'C'], ['A', 'B', 'A', 'A'], ['B', 'C', 'B', 'A']], 'CABC', False),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ([['A'] * 4 for _ in range(4)], 'A' * 9 + 'B'),
     lambda: False),
]
