# More tests for 76. Minimum Window Substring
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('ab', 'b', 'b'),
    ('abc', 'cba', 'abc'),
    ('bba', 'ab', 'ba'),
    ('cabwefgewcwaefgcf', 'cae', 'cwae'),
    ('aaabbb', 'ab', 'ab'),
    ('aA', 'Aa', 'aA'),
    ('ab', 'A', ''),
    ('a', 'b', ''),
    ('xyyzyzyx', 'xyz', 'zyx'),
    ('OUZODYXAZV', 'XYZ', 'YXAZ'),
    ('aabbc', 'abb', 'abb'),
    ('babcaAAA', 'c', 'c'),
    ('cbA', 'AcbA', ''),
    ('cAaaac', 'ab', ''),
    ('AAccAa', 'aAc', 'cAa'),
    ('b', 'cb', ''),
    ('AbaabAbca', 'aaa', 'aabAbca'),
    ('abcbAAcb', 'b', 'b'),
    ('caccbcc', 'cbca', 'accb'),
    ('accaa', 'bAcb', ''),
    ('bcac', 'AAc', ''),
    ('AAaAbAc', 'ccc', ''),
    ('baaAab', 'AAb', ''),
    ('cb', 'acAa', ''),
    ('Abb', 'Abc', ''),
    ('cccAbb', 'bab', ''),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 50000 + 'b' + 'c' * 49999, 'abc'),
     lambda: 'abc'),
]
