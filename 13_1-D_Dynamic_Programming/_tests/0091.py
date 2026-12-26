# More tests for 91. Decode Ways
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ('0', 0),
    ('1', 1),
    ('26', 2),
    ('100', 0),
    ('101', 1),
    ('110', 1),
    ('1111', 5),
    ('2611055971756562', 4),
    ('30', 0),
    ('301', 0),
    ('1201234', 3),
    ('20', 1),
    ('99', 1),
    ('2020', 1),
    ('1001', 0),
    ('123123', 9),
    ('00', 0),
    ('22', 2),
    ('6010', 0),
    ('5', 1),
    ('36', 1),
    ('02160', 0),
    ('27707121', 0),
    ('7', 1),
    ('6676', 1),
    ('924', 2),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ('1' * 100,),
     lambda: 573147844013817084101),
]
