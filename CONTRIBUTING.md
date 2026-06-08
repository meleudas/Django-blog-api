# Як долучитися

Дякуємо за інтерес до проєкту! Ось як зробити свій внесок.

## Початок роботи

1. Зробіть fork репозиторію
2. Клонуйте свій fork локально
3. Створіть віртуальне середовище та встановіть залежності:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
```

4. Скопіюйте `.env.example` у `.env` та налаштуйте змінні
5. Запустіть міграції: `python manage.py migrate`
6. Встановіть pre-commit hooks: `pre-commit install`

## Процес розробки

1. Створіть гілку від `main`: `git checkout -b feature/my-feature`
2. Внесіть зміни
3. Переконайтеся, що тести проходять: `pytest`
4. Переконайтеся, що lint чистий: `ruff check .`
5. Зробіть commit з описовим повідомленням
6. Відкрийте Pull Request до `main`

## Стиль коду

- Використовуйте [ruff](https://docs.astral.sh/ruff/) для форматування та lint
- Pre-commit hooks запускаються автоматично перед кожним commit
- Дотримуйтесь існуючих конвенцій іменування в проєкті

## Тести

- Додавайте тести для нового функціоналу в `blog/tests/`
- Запуск: `pytest`
- Мінімальне покриття: ключові API endpoints

## Повідомлення про баги

Використовуйте [issue template](.github/ISSUE_TEMPLATE/bug_report.yml) для опису проблеми. Вкажіть кроки відтворення, очікувану та фактичну поведінку.

## Запити функціоналу

Використовуйте [feature request template](.github/ISSUE_TEMPLATE/feature_request.yml) та опишіть use case.

## Pull Requests

- Один PR — одна логічна зміна
- Опишіть що змінено і навіщо
- Переконайтеся, що CI проходить (зелений badge)
