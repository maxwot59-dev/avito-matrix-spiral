from aiohttp import web
from aiohttp.test_utils import TestServer
import pytest

from avito_matrix import MatrixDownloadError, get_matrix


@pytest.mark.asyncio
async def test_get_matrix_from_http_server():
    async def matrix_handler(request):
        return web.Response(text="| 1 | 2 |\n| 3 | 4 |")

    app = web.Application()
    app.router.add_get("/matrix", matrix_handler)
    server = TestServer(app)
    await server.start_server()
    try:
        result = await get_matrix(str(server.make_url("/matrix")))
        assert result == [1, 3, 4, 2]
    finally:
        await server.close()


@pytest.mark.asyncio
async def test_http_error_is_wrapped():
    async def error_handler(request):
        return web.Response(status=503, text="Unavailable")

    app = web.Application()
    app.router.add_get("/matrix", error_handler)
    server = TestServer(app)
    await server.start_server()
    try:
        with pytest.raises(MatrixDownloadError):
            await get_matrix(str(server.make_url("/matrix")))
    finally:
        await server.close()
