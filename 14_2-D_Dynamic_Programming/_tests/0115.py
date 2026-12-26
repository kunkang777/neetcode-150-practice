# More tests for 115. Distinct Subsequences
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('a', 'a', 1),
    ('a', 'aa', 0),
    ('aaa', 'a', 3),
    ('aaa', 'aa', 3),
    ('abc', 'abc', 1),
    ('b', 'a', 0),
    ('abab', 'ab', 3),
    ('aabb', 'ab', 4),
    ('abcabc', 'abc', 4),
    ('ba', 'ab', 0),
    ('adbdadeecadeadeccaeaabdabdbcdabddddabcaaadbabaaedeeddeaeebcdeabcaaaeeaeeabcddcebddebeebedaecccbdcbcedbdaeaedcdebeecdaaedaacadbdccabddaddacdddc', 'bcddceeeebecbc', 700531452),
    ('bbccbabab', 'aa', 1),
    ('aaa', 'bb', 0),
    ('bbaa', 'bb', 1),
    ('a', 'baba', 0),
    ('bab', 'aa', 0),
    ('ccccba', 'aa', 0),
    ('bcbbbaca', 'abbb', 0),
    ('baaaaa', 'ab', 0),
    ('bb', 'b', 2),
    ('bababa', 'b', 3),
    ('baac', 'bbbb', 0),
    ('baab', 'bbba', 0),
    ('bc', 'bb', 0),
    ('cabba', 'b', 2),
    ('cbacac', 'aaba', 0),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('a' * 30, 'a' * 15),
     lambda: 155117520),
]
