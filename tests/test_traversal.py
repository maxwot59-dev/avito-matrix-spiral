from avito_matrix.traversal import spiral_counterclockwise


def test_avito_example():
    matrix = [
        [10, 20, 30, 40],
        [50, 60, 70, 80],
        [90, 100, 110, 120],
        [130, 140, 150, 160],
    ]
    assert spiral_counterclockwise(matrix) == [
        10, 50, 90, 130, 140, 150, 160, 120,
        80, 40, 30, 20, 60, 100, 110, 70,
    ]


def test_one_element():
    assert spiral_counterclockwise([[7]]) == [7]


def test_two_by_two():
    assert spiral_counterclockwise([[1, 2], [3, 4]]) == [1, 3, 4, 2]


def test_three_by_three():
    assert spiral_counterclockwise([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [
        1, 4, 7, 8, 9, 6, 3, 2, 5
    ]
