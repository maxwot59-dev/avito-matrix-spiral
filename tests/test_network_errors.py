"""Проверка преобразования сетевых ошибок в MatrixDownloadError."""
import asyncio
from unittest.mock import patch

import aiohttp
import pytest

from avito_matrix import MatrixDownloadError, get_matrix


@pytest.mark.asyncio
@pytest.mark.parametrize("error", [
    aiohttp.ClientConnectionError("Connection refused"),
    asyncio.TimeoutError(),
], ids=["connection-refused", "timeout"])
async def test_network_error_is_wrapped(error):
    with patch("aiohttp.ClientSession.get", side_effect=error):
        with pytest.raises(MatrixDownloadError) as caught:
            await get_matrix("http://127.0.0.1/matrix")
    assert caught.value.__cause__ is error
