"""Асинхронная загрузка матрицы с удалённого сервера."""

import asyncio

import aiohttp

from .exceptions import MatrixDownloadError
from .parser import parse_matrix
from .traversal import spiral_counterclockwise


async def get_matrix(url: str) -> list[int]:
    """Загружает матрицу по HTTP(S) и возвращает обход против часовой стрелки.

    Args:
        url: URL текстового файла с квадратной матрицей.

    Raises:
        MatrixDownloadError: если сервер вернул ошибочный статус или загрузка не удалась.
        MatrixFormatError: если содержимое ответа не является квадратной матрицей.
    """
    timeout = aiohttp.ClientTimeout(total=10)

    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url) as response:
                response.raise_for_status()
                content = await response.text()
    except (aiohttp.ClientError, asyncio.TimeoutError) as error:
        raise MatrixDownloadError(f"Не удалось загрузить матрицу: {error}") from error

    matrix = parse_matrix(content)
    return spiral_counterclockwise(matrix)
