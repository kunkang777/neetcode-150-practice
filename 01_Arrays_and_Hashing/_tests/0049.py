# More tests for 49. Group Anagrams
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['', ''], [['', '']]),
    (['ab', 'ba', 'abc'], [['ab', 'ba'], ['abc']]),
    (['aab', 'abb'], [['aab'], ['abb']]),
    (['bdddddddddd', 'bbbbbbbbbbc'], [['bdddddddddd'], ['bbbbbbbbbbc']]),
    (['', 'b', ''], [['', ''], ['b']]),
    (['cab', 'tin', 'pew', 'duh', 'may', 'ill', 'buy', 'bar', 'max', 'doc'], [['cab'], ['tin'], ['pew'], ['duh'], ['may'], ['ill'], ['buy'], ['bar'], ['max'], ['doc']]),
    (['ac', 'c'], [['ac'], ['c']]),
    (['', 'bbb', '', 'b'], [['', ''], ['bbb'], ['b']]),
    (['', 'cc', 'b', 'bc', '', 'bcb'], [['', ''], ['cc'], ['b'], ['bc'], ['bcb']]),
    (['ab'], [['ab']]),
    (['c', '', 'ab', 'ccb', 'b'], [['c'], [''], ['ab'], ['ccb'], ['b']]),
    (['cb', '', 'cba', '', 'a'], [['cb'], ['', ''], ['cba'], ['a']]),
    (['bba', 'bbb', 'c', 'bb', '', '', 'acc'], [['bba'], ['bbb'], ['c'], ['bb'], ['', ''], ['acc']]),
    (['abb', 'bbb', 'a', 'ab', 'bca', 'cca'], [['abb'], ['bbb'], ['a'], ['ab'], ['bca'], ['cca']]),
    (['ab', '', '', '', 'bc', 'b'], [['ab'], ['', '', ''], ['bc'], ['b']]),
    (['cc', 'aa', 'a', 'bcc', '', 'aa'], [['cc'], ['aa', 'aa'], ['a'], ['bcc'], ['']]),
    (['aaa', 'c', 'ba', 'b'], [['aaa'], ['c'], ['ba'], ['b']]),
    (['c', 'a', 'bac', 'cbc', 'aac', 'ac', ''], [['c'], ['a'], ['bac'], ['cbc'], ['aac'], ['ac'], ['']]),
    (['bb', 'aac'], [['bb'], ['aac']]),
    (['', 'ca', 'c', ''], [['', ''], ['ca'], ['c']]),
    (['ca', 'a'], [['ca'], ['a']]),
    (['bcb', 'aa'], [['bcb'], ['aa']]),
    (['ac'], [['ac']]),
    (['aca', 'cca'], [['aca'], ['cca']]),
    (['ba', 'cab', '', 'c'], [['ba'], ['cab'], [''], ['c']]),
    (['a', 'c', 'c', 'c', 'aa', 'cbb'], [['a'], ['c', 'c', 'c'], ['aa'], ['cbb']]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: ([x + y for x in 'abcdefghijklmnopqrstuvwxyz' for y in 'abcdefghijklmnopqrstuvwxyz'] * 10,),
     lambda: [([x + y, y + x] if x != y else [x + x]) * 10 for x in 'abcdefghijklmnopqrstuvwxyz' for y in 'abcdefghijklmnopqrstuvwxyz' if x <= y]),
]
