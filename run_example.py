"""Запуск примера из официального задания Avito."""

import asyncio

from avito_matrix import get_matrix

SOURCE_URL = (
    "https://raw.githubusercontent.com/avito-tech/"
    "python-trainee-assignment/main/matrix.txt"
)


async def main() -> None:
    result = await get_matrix(SOURCE_URL)
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
