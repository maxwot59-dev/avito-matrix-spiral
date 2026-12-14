# Avito: асинхронная загрузка матрицы и обход по спирали

Решение реального тестового задания Avito: [исходное задание](https://github.com/avito-tech/python-trainee-assignment).

## Что реализовано

- `async get_matrix(url)` асинхронно загружает текст матрицы по HTTP(S) с помощью `aiohttp`.
- Текст разбирается в квадратную матрицу целых неотрицательных чисел.
- Элементы возвращаются списком в порядке обхода против часовой стрелки, начиная с левого верхнего угла.
- HTTP- и сетевые ошибки, включая тайм-аут, преобразуются в `MatrixDownloadError`.
- Некорректный формат данных приводит к `MatrixFormatError`.
- Добавлены тесты для примера Avito, матриц разных размеров, некорректных данных и HTTP-ошибки.

## Что не входит в объём

- Публикация пакета в PyPI.
- Docker и развёртывание на сервере.
- Дополнительный интерфейс командной строки или веб-интерфейс.

## Требования

Python 3.10 или новее.

## Установка и запуск тестов

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Установить зависимости и запустить тесты:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## Пример использования

```python
import asyncio
from avito_matrix import get_matrix

SOURCE_URL = (
    "https://raw.githubusercontent.com/avito-tech/"
    "python-trainee-assignment/main/matrix.txt"
)

result = asyncio.run(get_matrix(SOURCE_URL))
print(result)
```

Ожидаемый результат для матрицы из исходного задания:

```python
[10, 50, 90, 130, 140, 150, 160, 120, 80, 40, 30, 20, 60, 100, 110, 70]
```

## Структура проекта

- `avito_matrix/client.py` — асинхронная HTTP-загрузка и публичная функция `get_matrix`.
- `avito_matrix/parser.py` — разбор и проверка формата матрицы.
- `avito_matrix/traversal.py` — алгоритм обхода по спирали.
- `avito_matrix/exceptions.py` — исключения библиотеки.
- `tests/` — автоматические тесты.

## Принятые решения и ограничения

- Матрица должна быть квадратной, содержать целые неотрицательные числа и иметь формат строк с символами `|`, как в исходном задании.
- Тайм-аут HTTP-запроса установлен в 10 секунд.
- Для ошибок HTTP и сети используется единое исключение `MatrixDownloadError`; ошибки формата данных сообщаются отдельно через `MatrixFormatError`.

Также можно проверить работу на исходной матрице одной командой:

```bash
python run_example.py
```
