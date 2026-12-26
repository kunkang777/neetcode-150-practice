# More tests for 3. Longest Substring Without Repeating Characters
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('au', 2),
    ('dvdf', 3),
    ('tmmzuxt', 5),
    ('aab', 2),
    ('a b a', 3),
    ('bbbb', 1),
    ('abcdef', 6),
    ('aabaab!bb', 3),
    ('ohvhjdml', 6),
    (' cb', 3),
    (' bdc d  a', 4),
    ('   bddb b', 3),
    ('ab', 2),
    (' d b  bd d', 3),
    ('ab acdb ', 5),
    (' ddbbcb', 2),
    (' b', 2),
    ('db  d', 3),
    ('cd d ', 3),
    ('dbb ', 2),
    ('  b c adad', 4),
    ('ca ', 3),
    ('cdbbcdb', 3),
    ('b d', 3),
    ('baabdcbaa', 4),
    ('adc', 3),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('abcdefghijklmnopqrstuvwxyz0123456789' * 1300,),
     lambda: 36),
]
