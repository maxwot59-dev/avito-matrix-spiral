"""Исключения библиотеки для загрузки и обработки матрицы."""


class MatrixError(Exception):
    """Базовая ошибка библиотеки."""


class MatrixDownloadError(MatrixError):
    """Ошибка при загрузке матрицы по HTTP(S)."""


class MatrixFormatError(MatrixError):
    """Содержимое ответа не соответствует формату квадратной матрицы."""
