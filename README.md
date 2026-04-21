# Cities Map

Проект для создания интерактивной карты городов Пермского края.

## Установка

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# или
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

## Запуск

**Запуск Streamlit приложения:**
```bash
streamlit run app.py
```

Приложение будет доступно по адресу: http://localhost:8501

## Функции

- Интерактивная карта России с маркерами городов
- Отображение городов Пермского края из файла `cities.csv`
- Таблица с координатами городов
- Интерактивные маркеры с названиями городов

## Тестирование

```bash
pytest
```
