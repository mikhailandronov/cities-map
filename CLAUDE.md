# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Cities Map - интерактивное веб-приложение на Python для отображения городов на карте с использованием Streamlit и Folium. Проект загружает данные о городах из CSV файла и отображает их на интерактивной карте с автоматическим масштабированием.

## Development Environment

**Виртуальное окружение уже создано:**
```bash
# Активация (Windows)
venv\Scripts\activate

# Активация (Linux/Mac)
source venv/bin/activate
```

**Установка зависимостей:**
```bash
pip install -r requirements.txt
```

**Запуск приложения:**
```bash
streamlit run app.py
```

Приложение будет доступно по адресу: http://localhost:8501

## Architecture

**Основные компоненты в [`app.py`](app.py):**

- `load_cities_data()` - загружает данные из CSV используя pandas
- `create_map()` - создает базовую Folium карту (без жестких координат)
- `add_city_markers()` - добавляет маркеры городов на карту (иконки-звезды)
- `fit_map_to_cities()` - автоматически вычисляет границы и масштабирует карту чтобы показать все города с запасом
- `main()` - основная функция Streamlit приложения

**Формат данных [`cities.csv`](cities.csv):**
```csv
название_города,широта,долгота
Город,58.0104,56.2294
```

**Ключевые зависимости:**
- Streamlit - веб-интерфейс
- Folium - интерактивные карты
- streamlit-folium - интеграция Folium в Streamlit
- Pandas - обработка данных из CSV

**Автоматическое масштабирование:**
Карта использует `fit_bounds()` для автоматического подбора zoom на основе минимальных/максимальных координат всех городов с 50% запасом (padding).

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

## Конвенции

- Python 3+ (текущая версия 3.14.4)
- Используйте type hints для функций
- Форматируйте код с Black (line length = 88)
- Пишите тесты в каталоге `tests/` с использованием pytest
- Названия полей в CSV файле на русском языке: название_города, широта, долгота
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
