# More tests for 678. Valid Parenthesis String
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (')', False),
    ('*', True),
    ('(', False),
    ('(*', True),
    ('*)', True),
    ('*(', False),
    ('((*)', True),
    ('(*)(*', True),
    ('**((', False),
    ('*)(', False),
    ('(*)(', False),
    ('()(', False),
    ('(((*)', False),
    ('*))', False),
    ('(()', False),
    ('((**', True),
    ('(((((*(()((((*((**(((()()*)()()()*((((**)())*()))()()(((())())()))())))', False),
    ('***', True),
    (')))*', False),
    (')*()*', False),
    ('*)((*()', False),
    (')*)(**', False),
    (')*()', False),
    ('**(', False),
    ('*)(*)', True),
    ('(**', True),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('(' * 51 + '*' * 49,),
     lambda: False),
    (lambda: ('*' * 100,),
     lambda: True),
]
