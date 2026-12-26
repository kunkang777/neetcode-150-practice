# More tests for 424. Longest Repeating Character Replacement
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('AAAA', 0, 4),
    ('ABAB', 0, 1),
    ('ABBB', 2, 4),
    ('ABCDE', 5, 5),
    ('BAAAB', 2, 5),
    ('AAAB', 0, 3),
    ('A', 1, 1),
    ('ABAA', 0, 2),
    ('CBABA', 0, 1),
    ('CCBBBBC', 3, 7),
    ('CBCCABCBA', 1, 4),
    ('BAAAABC', 0, 4),
    ('CBAAAACACB', 2, 7),
    ('CCC', 3, 3),
    ('CCCBC', 3, 5),
    ('BA', 0, 1),
    ('ABCBCB', 0, 1),
    ('BBAABA', 2, 5),
    ('ABCBBABCBC', 3, 8),
    ('AAC', 1, 3),
    ('CA', 0, 1),
    ('CCBA', 1, 3),
    ('BABACAA', 2, 6),
    ('BBAAAA', 2, 6),
    ('CCABCABC', 1, 3),
    ('ABCAA', 0, 2),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('AB' * 50000, 1000),
     lambda: 2001),
]
