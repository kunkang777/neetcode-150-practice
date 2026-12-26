# More tests for 20. Valid Parentheses
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('}', False),
    ('([{}])', True),
    ('((', False),
    ('))', False),
    ('){', False),
    ('(())', True),
    ('(}', False),
    ('([}}])', False),
    ('()(', False),
    ('())', False),
    ('[()]{}', True),
    ('(((', False),
    ('(()', False),
    ('{{}}', True),
    ('()[([])]', True),
    ('{(]}', False),
    ('}}(}', False),
    ('({})', True),
    ('[{(())}]', True),
    ('[]{}{}', True),
    ('}[]]', False),
    ('](([', False),
    ('(]{}[](){}', False),
    ('[]{}({}())', True),
    ('{}(({()}', False),
    ('](]', False),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('(' * 5000 + ')' * 5000,),
     lambda: True),
    (lambda: ('([{' * 1500 + '}])' * 1499 + '}]',),
     lambda: False),
]
