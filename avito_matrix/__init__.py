"""Библиотека для асинхронной загрузки и обхода матриц."""

from .client import get_matrix
from .exceptions import MatrixDownloadError, MatrixError, MatrixFormatError

__all__ = ["get_matrix", "MatrixError", "MatrixDownloadError", "MatrixFormatError"]
