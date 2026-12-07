# QAP24 Python Project

Учебный проект по автоматизации тестирования на Python. В проекте есть модульные тесты на pytest, браузерные тесты на Playwright и учебные материалы по уровням тестирования. Для запуска тестов локальный сервер, учётная запись и файл `.env` не нужны.

## Быстрый старт

### 1. Создайте и активируйте виртуальное окружение

```bash
cd /Users/elenayanushevskaya/QAP/qap24_python_project
python3.14 --version
python3.14 -m venv .venv
source .venv/bin/activate
```

### 2. Установите зависимости Python

В активированном окружении выполните:

```bash
python -m pip install -r requirements.txt
python -m pip install pytest-playwright
```

Из `requirements.txt` устанавливаются pytest, Playwright, Ruff и pre-commit. Плагин `pytest-playwright` устанавливается отдельно и добавляет фикстуру `page` для браузерных тестов.

### 3. Установите Chromium для Playwright

```bash
python -m playwright install chromium
```

## Настройка Ruff и pre-commit

После установки зависимостей Python один раз подключите Git-хук в локальной копии репозитория.

```bash
python -m pre_commit install
```

Запустите все хуки вручную, чтобы проверить проект сразу. При первом запуске pre-commit скачает зависимости хуков.

```bash
python -m pre_commit run --all-files
```

После настройки Git запускает хуки при каждом коммите. Некоторые хуки исправляют файлы. Если это произошло, проверьте правки через `git diff`, добавьте нужные файлы в индекс и повторите коммит.

### Запуск Ruff вручную

```bash
python -m ruff check .
python -m ruff format --check .
```

Первая команда запускает линтер, вторая проверяет форматирование. Чтобы применить доступные автоисправления линтера и отформатировать код, выполните:

```bash
python -m ruff check --fix .
python -m ruff format .
```

## Если тесты не запускаются

- `fixture 'page' not found` — активируйте `.venv` и выполните `python -m pip install pytest-playwright`.
- `Executable doesn't exist` при запуске браузера — выполните `python -m playwright install chromium` из того же виртуального окружения.
- `No module named pytest` — убедитесь, что активировано `.venv`, и повторите установку зависимостей.
