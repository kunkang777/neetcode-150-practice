# More tests for 295. Find Median From Data Stream
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['MedianFinder', 'addNum', 'findMedian'], [[], [5], []], [None, None, 5]),
    (['MedianFinder', 'addNum', 'addNum', 'findMedian'], [[], [2], [2], []], [None, None, None, 2.0]),
    (['MedianFinder', 'addNum', 'addNum', 'addNum', 'findMedian'], [[], [3], [1], [2], []], [None, None, None, None, 2]),
    (['MedianFinder', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'findMedian'], [[], [-1], [], [-2], [], [-3], [], [-4], [], [-5], []], [None, None, -1, None, -1.5, None, -2, None, -2.5, None, -3]),
    (['MedianFinder', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'findMedian'], [[], [6], [], [10], [], [2], []], [None, None, 6, None, 8.0, None, 6]),
    (['MedianFinder', 'addNum', 'addNum', 'findMedian'], [[], [100000], [-100000], []], [None, None, None, 0.0]),
    (['MedianFinder', 'addNum', 'addNum', 'addNum', 'addNum', 'findMedian', 'findMedian'], [[], [-2], [-3], [1], [-4], [], []], [None, None, None, None, None, -2.5, -2.5]),
    (['MedianFinder', 'addNum', 'addNum', 'addNum', 'findMedian', 'findMedian', 'addNum', 'addNum', 'findMedian', 'findMedian'], [[], [9], [5], [-7], [], [], [-6], [-8], [], []], [None, None, None, None, 5, 5, None, None, -6, -6]),
    (['MedianFinder', 'addNum', 'addNum', 'addNum', 'findMedian', 'addNum', 'addNum', 'addNum', 'addNum', 'findMedian'], [[], [0], [-9], [-1], [], [3], [-7], [5], [0], []], [None, None, None, None, -1, None, None, None, None, 0]),
    (['MedianFinder', 'addNum', 'findMedian', 'findMedian', 'findMedian', 'addNum', 'addNum', 'addNum', 'addNum', 'findMedian'], [[], [-1], [], [], [], [1], [7], [9], [3], []], [None, None, -1, -1, -1, None, None, None, None, 3]),
    (['MedianFinder', 'addNum', 'addNum', 'addNum', 'addNum', 'addNum', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'addNum', 'findMedian'], [[], [1], [-3], [4], [-7], [7], [6], [], [-2], [], [-3], [8], []], [None, None, None, None, None, None, None, 2.5, None, 1, None, None, 1]),
    (['MedianFinder', 'addNum', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'findMedian'], [[], [5], [-2], [], [-1], [], [7], []], [None, None, None, 1.5, None, -1, None, 2.0]),
    (['MedianFinder', 'addNum', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'findMedian'], [[], [7], [5], [], [4], [], [9], [], [5], []], [None, None, None, 6.0, None, 5, None, 6.0, None, 5]),
    (['MedianFinder', 'addNum', 'findMedian', 'addNum', 'addNum', 'findMedian', 'addNum', 'findMedian'], [[], [-1], [], [7], [-8], [], [-3], []], [None, None, -1, None, None, -1, None, -2.0]),
    (['MedianFinder', 'addNum', 'addNum', 'addNum', 'findMedian', 'addNum', 'addNum', 'findMedian', 'findMedian', 'findMedian', 'findMedian', 'findMedian', 'findMedian'], [[], [6], [-8], [-7], [], [6], [3], [], [], [], [], [], []], [None, None, None, None, -7, None, None, 3, 3, 3, 3, 3, 3]),
    (['MedianFinder', 'addNum', 'addNum', 'addNum', 'findMedian', 'addNum', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'addNum', 'addNum', 'findMedian'], [[], [-4], [4], [-9], [], [2], [0], [], [2], [], [-9], [1], [6], []], [None, None, None, None, -4, None, None, 0, None, 1.0, None, None, None, 1]),
    (['MedianFinder', 'addNum', 'addNum', 'addNum', 'addNum', 'addNum', 'addNum', 'addNum', 'findMedian', 'findMedian', 'addNum', 'addNum', 'addNum', 'findMedian'], [[], [5], [-7], [-6], [-2], [-6], [9], [8], [], [], [5], [7], [3], []], [None, None, None, None, None, None, None, None, -2, -2, None, None, None, 4.0]),
    (['MedianFinder', 'addNum', 'addNum', 'findMedian'], [[], [5], [-7], []], [None, None, None, -1.0]),
    (['MedianFinder', 'addNum', 'addNum', 'findMedian'], [[], [-2], [1], []], [None, None, None, -0.5]),
    (['MedianFinder', 'addNum', 'addNum', 'addNum', 'findMedian', 'findMedian', 'findMedian', 'addNum', 'findMedian'], [[], [-3], [-3], [9], [], [], [], [4], []], [None, None, None, None, -3, -3, -3, None, 0.5]),
    (['MedianFinder', 'addNum', 'findMedian', 'addNum', 'addNum', 'findMedian', 'findMedian', 'addNum', 'findMedian'], [[], [5], [], [-2], [-5], [], [], [3], []], [None, None, 5, None, None, -2, -2, None, 0.5]),
    (['MedianFinder', 'addNum', 'addNum', 'findMedian', 'addNum', 'addNum', 'findMedian'], [[], [4], [-9], [], [-6], [-5], []], [None, None, None, -2.5, None, None, -5.5]),
    (['MedianFinder', 'addNum', 'addNum', 'findMedian', 'findMedian', 'addNum', 'findMedian', 'findMedian', 'addNum', 'addNum', 'addNum', 'addNum', 'findMedian'], [[], [-8], [5], [], [], [-2], [], [], [-3], [0], [1], [0], []], [None, None, None, -1.5, -1.5, None, -2, -2, None, None, None, None, 0]),
    (['MedianFinder', 'addNum', 'findMedian', 'addNum', 'addNum', 'findMedian', 'findMedian', 'findMedian', 'findMedian', 'findMedian', 'addNum', 'findMedian'], [[], [-9], [], [7], [1], [], [], [], [], [], [4], []], [None, None, -9, None, None, 1, 1, 1, 1, 1, None, 2.5]),
    (['MedianFinder', 'addNum', 'findMedian', 'findMedian'], [[], [-9], [], []], [None, None, -9, -9]),
    (['MedianFinder', 'addNum', 'findMedian', 'findMedian'], [[], [7], [], []], [None, None, 7, 7]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (['MedianFinder'] + ['addNum', 'findMedian'] * 15000, [[]] + [x for i in range(15000) for x in ([i], [])]),
     lambda: [None] + [x for i in range(15000) for x in (None, i / 2)]),
]
