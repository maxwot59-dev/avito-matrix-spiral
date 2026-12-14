"""Обход квадратной матрицы по спирали."""


def spiral_counterclockwise(matrix: list[list[int]]) -> list[int]:
    """Возвращает элементы матрицы по спирали против часовой стрелки от левого верхнего угла."""
    if not matrix:
        return []

    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    result: list[int] = []

    while top <= bottom and left <= right:
        for row_index in range(top, bottom + 1):
            result.append(matrix[row_index][left])
        left += 1

        for column_index in range(left, right + 1):
            result.append(matrix[bottom][column_index])
        bottom -= 1

        if left <= right:
            for row_index in range(bottom, top - 1, -1):
                result.append(matrix[row_index][right])
            right -= 1

        if top <= bottom:
            for column_index in range(right, left - 1, -1):
                result.append(matrix[top][column_index])
            top += 1

    return result
