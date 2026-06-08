# Django Blog API

![CI](https://github.com/meleudas/Django-blog-api/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Read-only REST API для блогу, побудований на Django REST Framework. Підтримує категорії, авторів, вкладені коментарі, статистику та JWT-аутентифікацію.

## Можливості

- Список та деталі опублікованих постів з пагінацією
- Фільтрація постів за категорією та автором
- Вкладені коментарі (replies)
- Автоматичний розрахунок часу читання
- Лічильник переглядів постів
- Статистика блогу (топ пости, топ автори)
- JWT-аутентифікація для захищених endpoints
- Swagger UI документація
- Management-команда для наповнення тестовими даними

## Стек

- Python 3.12
- Django 5.2
- Django REST Framework
- SQLite
- Pillow
- drf-spectacular (Swagger)
- djangorestframework-simplejwt

## Швидкий старт

```bash
git clone https://github.com/meleudas/Django-blog-api.git
cd Django-blog-api
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/macOS
pip install -r requirements.txt
copy .env.example .env        # Windows
# cp .env.example .env        # Linux/macOS
python manage.py migrate
python manage.py populate_blog
python manage.py runserver
```

API доступне за адресою: http://127.0.0.1:8000/api/

Swagger UI: http://127.0.0.1:8000/api/docs/

## API Endpoints

Базовий URL: `/api/`

| Метод | Endpoint | Опис | Доступ |
|-------|----------|------|--------|
| GET | `/posts/` | Список опублікованих постів | Публічний |
| GET | `/posts/<id>/` | Деталі поста (+ інкремент переглядів) | Публічний |
| GET | `/posts/<id>/comments/` | Коментарі до поста | Публічний |
| GET | `/categories/` | Список категорій | Публічний |
| GET | `/categories/<id>/posts/` | Пости категорії | Публічний |
| GET | `/authors/` | Список авторів | Публічний |
| GET | `/authors/<id>/posts/` | Пости автора | Публічний |
| GET | `/my-posts/` | Пости поточного користувача | JWT |
| GET | `/popular/` | Топ-5 популярних постів | Публічний |
| GET | `/statistics/` | Статистика блогу | Публічний |
| POST | `/auth/token/` | Отримати JWT access/refresh token | Публічний |
| POST | `/auth/token/refresh/` | Оновити access token | Публічний |

### JWT-аутентифікація

```bash
curl -X POST http://127.0.0.1:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "user1", "password": "password123"}'
```

Використання token:

```bash
curl http://127.0.0.1:8000/api/my-posts/ \
  -H "Authorization: Bearer <access_token>"
```

## Тести

```bash
pip install -r requirements-dev.txt
pytest
```

## Lint

```bash
pip install -r requirements-dev.txt
ruff check .
ruff format --check .
pre-commit install   # для автоматичної перевірки перед комітом
```

## Запуск через Docker

```bash
docker compose up --build
```

API буде доступне на http://localhost:8000/api/

## Структура проєкту

```
Django-blog-api/
├── blog/                  # Django app (models, views, serializers)
├── config/                # Налаштування проєкту
├── manage.py
├── requirements.txt
├── requirements-dev.txt
├── Dockerfile
└── docker-compose.yml
```

## Ліцензія

MIT — див. [LICENSE](LICENSE).
