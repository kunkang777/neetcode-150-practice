# More tests for 647. Palindromic Substrings
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('aa', 3),
    ('ab', 2),
    ('aba', 4),
    ('aaaa', 10),
    ('abcba', 7),
    ('racecar', 10),
    ('abab', 6),
    ('bbaaabb', 14),
    ('baa', 4),
    ('cbacccbcb', 14),
    ('bbbab', 9),
    ('baabbba', 13),
    ('bbababbb', 17),
    ('aaaaabaa', 21),
    ('abaabbbca', 15),
    ('bababba', 13),
    ('ac', 2),
    ('bcbacab', 10),
    ('cacccbaba', 15),
    ('cc', 3),
    ('abb', 4),
    ('b', 1),
    ('bab', 4),
    ('aabbbbab', 17),
    ('baacaaa', 13),
    ('abca', 4),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 1000,),
     lambda: 500500),
]
