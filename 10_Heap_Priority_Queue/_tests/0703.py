# More tests for 703. Kth Largest Element in a Stream
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    (['KthLargest', 'add', 'add'], [[1, []], [-1], [1]], [None, -1, 1]),
    (['KthLargest', 'add', 'add', 'add'], [[2, [0]], [-1], [1], [-2]], [None, -1, 0, 0]),
    (['KthLargest', 'add', 'add', 'add'], [[3, [5, 5]], [5], [5], [6]], [None, 5, 5, 5]),
    (['KthLargest', 'add', 'add', 'add'], [[2, [7, 7, 7, 7, 8, 3]], [2], [10], [9]], [None, 7, 8, 9]),
    (['KthLargest', 'add'], [[1, [-2]], [-3]], [None, -2]),
    (['KthLargest', 'add', 'add', 'add', 'add'], [[2, [0, 0, -1, -3, 5]], [4], [6], [6], [1]], [None, 4, 5, 6, 6]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add'], [[4, [3, 2, 3]], [-4], [2], [2], [-6], [6], [-1]], [None, -4, 2, 2, 2, 2, 2]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add'], [[3, [3, -4, 2, -4, 1, -4]], [-3], [-2], [2], [1], [-6], [2]], [None, 1, 1, 2, 2, 2, 2]),
    (['KthLargest', 'add', 'add'], [[3, [2, -5]], [0], [-2]], [None, -5, -2]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add', 'add', 'add'], [[3, [3, -5, 4, -3, 4]], [-6], [-4], [6], [7], [-1], [7], [1], [-5]], [None, 3, 3, 4, 4, 4, 6, 6, 6]),
    (['KthLargest', 'add', 'add', 'add'], [[4, [-1, 1, 2]], [-1], [-3], [5]], [None, -1, -1, -1]),
    (['KthLargest', 'add', 'add', 'add'], [[2, [-1, 1, 2, 2, 0]], [0], [2], [-3]], [None, 2, 2, 2]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add', 'add'], [[2, [4, 0, 1, 4, 4]], [3], [6], [4], [7], [-1], [-1], [0]], [None, 4, 4, 4, 6, 6, 6, 6]),
    (['KthLargest', 'add', 'add', 'add', 'add'], [[3, [5, 0, 5]], [4], [0], [-2], [-2]], [None, 4, 4, 4, 4]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add', 'add'], [[1, [-3]], [3], [-5], [-3], [2], [1], [4], [-1]], [None, 3, 3, 3, 3, 3, 4, 4]),
    (['KthLargest', 'add', 'add'], [[1, [-2, -4]], [-1], [3]], [None, -1, 3]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add'], [[1, [-5, 1, 1]], [-6], [-5], [3], [6], [7], [0]], [None, 1, 1, 3, 6, 7, 7]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add', 'add', 'add'], [[1, [3, -5, 2, -3]], [-5], [4], [2], [1], [-3], [-5], [4], [-3]], [None, 3, 4, 4, 4, 4, 4, 4, 4]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add', 'add'], [[1, [-3, -3, -4, -3]], [5], [2], [-2], [0], [0], [3], [6]], [None, 5, 5, 5, 5, 5, 5, 6]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add'], [[2, [-5, -1, 1]], [-5], [0], [0], [3], [1]], [None, -1, 0, 0, 1, 1]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add', 'add', 'add'], [[3, [2, 1, 0]], [-2], [0], [-3], [-2], [7], [7], [-6], [1]], [None, 0, 0, 0, 0, 1, 2, 2, 2]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add'], [[3, [-1, 0]], [-6], [5], [0], [-4], [-6]], [None, -6, -1, 0, 0, 0]),
    (['KthLargest', 'add', 'add', 'add', 'add'], [[2, [5, 0]], [-2], [-2], [4], [-1]], [None, 0, 0, 4, 4]),
    (['KthLargest', 'add', 'add', 'add'], [[4, [1, 5, -1, 3, 4, 4, -2]], [-3], [-6], [-5]], [None, 3, 3, 3]),
    (['KthLargest', 'add', 'add', 'add', 'add', 'add', 'add', 'add', 'add'], [[4, [4, 0, -5, -5]], [-2], [-2], [4], [-3], [-6], [-3], [7], [0]], [None, -5, -2, -2, -2, -2, -2, 0, 0]),
    (['KthLargest', 'add', 'add'], [[3, [4, 5, -5]], [-4], [5]], [None, -4, 4]),
]

# Large inputs that catch slow answers: (inputs, expected answer).
SPEED = [
    (lambda: (['KthLargest'] + ['add'] * 10000, [[500, list(range(1000))]] + [[-1]] * 10000),
     lambda: [None] + [500] * 10000),
]
