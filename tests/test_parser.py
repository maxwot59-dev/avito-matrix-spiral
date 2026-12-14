import pytest

from avito_matrix.exceptions import MatrixFormatError
from avito_matrix.parser import parse_matrix


def test_parse_matrix():
    content = """+-----+-----+
|  10 |  20 |
+-----+-----+
|  30 |  40 |
+-----+-----+
"""
    assert parse_matrix(content) == [[10, 20], [30, 40]]


def test_reject_non_square_matrix():
    with pytest.raises(MatrixFormatError):
        parse_matrix("| 1 | 2 |\n| 3 | 4 |\n| 5 | 6 |")


def test_reject_negative_values():
    with pytest.raises(MatrixFormatError):
        parse_matrix("| -1 |\n")


def test_reject_empty_content():
    with pytest.raises(MatrixFormatError):
        parse_matrix("нет матрицы")


def test_reject_malformed_pipe_row():
    with pytest.raises(MatrixFormatError):
        parse_matrix("| 1 | 2 |\n| 3 |\n| 5 | 6 |")
