"""Разбор текстового представления матрицы."""

import re

from .exceptions import MatrixFormatError

_ROW_PATTERN = re.compile(r"^\s*\|(.+)\|\s*$")


def parse_matrix(content: str) -> list[list[int]]:
    """Преобразует таблицу с разделителями | в квадратную матрицу целых чисел."""
    rows: list[list[int]] = []

    for line_number, line in enumerate(content.splitlines(), start=1):
        if not line.strip() or line.lstrip().startswith("+"):
            continue

        match = _ROW_PATTERN.match(line)
        if not match:
            if "|" in line:
                raise MatrixFormatError(
                    f"Некорректный формат строки {line_number} матрицы"
                )
            continue

        cells = [cell.strip() for cell in match.group(1).split("|")]
        if not cells or any(not cell for cell in cells):
            raise MatrixFormatError(
                f"Пустое значение в строке {line_number} матрицы"
            )

        try:
            row = [int(cell) for cell in cells]
        except ValueError as error:
            raise MatrixFormatError(
                f"Некорректное целое число в строке {line_number} матрицы"
            ) from error

        if any(value < 0 for value in row):
            raise MatrixFormatError("Матрица должна содержать неотрицательные числа")

        rows.append(row)

    if not rows:
        raise MatrixFormatError("В ответе не найдены строки матрицы")

    size = len(rows)
    if any(len(row) != size for row in rows):
        raise MatrixFormatError("Матрица должна быть квадратной (N x N)")

    return rows
