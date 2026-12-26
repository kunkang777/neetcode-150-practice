# More tests for 72. Edit Distance
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('', '', 0),
    ('a', '', 1),
    ('', 'ab', 2),
    ('ab', 'a', 1),
    ('a', 'ab', 1),
    ('kitten', 'sitting', 3),
    ('ab', 'ba', 2),
    ('abc', 'yabd', 2),
    ('a', 'b', 1),
    ('abc', 'abc', 0),
    ('park', 'spake', 3),
    ('sea', 'eat', 2),
    ('zoologicoarchaeologist', 'zoogeologist', 10),
    ('cbbacb', 'abbba', 4),
    ('c', 'caaaaa', 5),
    ('cccbac', 'ba', 4),
    ('cbaca', 'bcbc', 3),
    ('abca', '', 4),
    ('b', 'cba', 2),
    ('abac', 'bcbcc', 3),
    ('cb', 'c', 1),
    ('ccabbb', 'bbacac', 5),
    ('abcca', 'aca', 2),
    ('caac', 'abccab', 4),
    ('', 'b', 1),
    ('c', 'baacc', 4),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('ab' * 50, 'ba' * 50),
     lambda: 2),
]
