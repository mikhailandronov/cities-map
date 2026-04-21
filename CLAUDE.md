# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Cities Map - Python проект для создания интерактивной карты городов. Проект только инициализирован и находится в разработке.

## Development Environment

**Установка зависимостей:**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

**Запуск приложения:**
```bash
python main.py
```

## Тестирование

**Запуск всех тестов:**
```bash
pytest
```

**Запуск конкретного теста:**
```bash
pytest tests/test_specific.py::test_function
```

**Запуск тестов с покрытием:**
```bash
pytest --cov=. --cov-report=html
```

## Качество кода

**Форматирование кода (Black):**
```bash
black .
```

**Проверка стиля (Flake8):**
```bash
flake8 .
```

**Типизация (MyPy):**
```bash
mypy .
```

## Структура проекта

```
cities-map/
├── main.py              # Точка входа в приложение
├── requirements.txt     # Зависимости Python
├── README.md           # Документация проекта
├── CLAUDE.md           # Этот файл
└── .gitignore          # Git ignore правила
```

## Конвенции

- Python 3+
- Используйте type hints для функций
- Форматируйте код с Black (line length = 88)
- Пишите тесты в каталоге `tests/` с использованием pytest
- Следуйте PEP 8 для стиля кода

## Git

**Просмотр статуса:**
```bash
git status
```

**Коммит изменений:**
```bash
git add .
git commit -m "описание изменений"
```
