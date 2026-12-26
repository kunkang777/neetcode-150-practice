# More tests for 97. Interleaving String
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('', '', 'a', False),
    ('a', '', 'c', False),
    ('', 'b', 'b', True),
    ('a', 'b', 'ab', True),
    ('a', 'b', 'ba', True),
    ('ab', 'cd', 'acdb', True),
    ('ab', 'cd', 'adcb', False),
    ('aa', 'ab', 'aaba', True),
    ('a', 'b', 'a', False),
    ('a', 'b', 'abb', False),
    ('db', 'b', 'cbb', False),
    ('abc', 'abc', 'aabbcc', True),
    ('aabcc', 'dbbca', 'aadbcbbcac', True),
    ('aabba', 'ab', 'abaabba', True),
    ('bbabb', 'a', 'abbaba', False),
    ('ba', 'b', 'bbb', False),
    ('babbb', 'baabb', 'babbbababb', True),
    ('bbabb', 'bbaa', 'bbbbaaabba', False),
    ('bbbb', 'ab', 'abbbba', False),
    ('', 'a', 'a', True),
    ('aabbb', 'aba', 'aabaabbb', True),
    ('', 'aaba', 'aaba', True),
    ('aaaaa', 'b', 'baaabaa', False),
    ('aaaba', 'bbab', 'aababbaab', True),
    ('aba', 'a', 'aaba', True),
    ('babaa', 'babab', 'bababbabaaa', False),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 100, 'a' * 99 + 'b', 'a' * 98 + 'b' + 'a' * 101),
     lambda: False),
]
