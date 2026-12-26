# More tests for 269. Alien Dictionary
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['z'], 'z'),
    (['z', 'z'], 'z'),
    (['abc', 'ab', 'b'], ''),
    (['z', 'x', 'a', 'zb', 'zx'], ''),
    (['hrn', 'hrf', 'er', 'enn', 'rfnn'], 'hernf'),
    (['b', 'a'], 'ba'),
    (['a', 'b', 'a'], ''),
    (['ba', 'bc', 'ac', 'cab'], 'bac'),
    (['wrtkj', 'wrt'], ''),
    (['ya', 'a', 'zzz'], 'yaz'),
    (['a', 'ax', 'x', 'xxa'], 'ax'),
    (['a', 'z', 'zxa', 'zxx', 'x', 'xax', 'xza'], 'azx'),
    (['x', 'c', 'cc', 'cb', 'bcb', 'bb'], 'xcb'),
    (['bb', 'y', 'xxb'], 'byx'),
    (['aaa', 'caa'], 'ac'),
    (['by', 'xyx', 'b'], ''),
    (['b', 'bab', 'c', 'a', 'aba', 'aaa'], 'bca'),
    (['yaa', 'a', 'y', 'ya'], ''),
    (['cxc', 'cxx', 'x', 'cx'], ''),
    (['xx', 'xxx', 'xb', 'xbb', 'bxb', 'bb'], 'xb'),
    (['xx', 'ax', 'aa'], 'xa'),
    (['b', 'zb'], 'bz'),
    (['yy', 'yzy', 'zy'], 'yz'),
    (['xcz', 'xcx', 'cc'], 'zxc'),
    (['xxx', 'c', 'cxx', 'cc'], 'xc'),
    (['c', 'caa', 'a'], 'ca'),
]

SPEED = []
