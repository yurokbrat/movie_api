# Movie API

REST API для управления фильмами, жанрами и рейтингами, построенное на фреймворке Litestar с использованием SQLAlchemy и PostgreSQL.

## Установка

1. Клонируйте репозиторий:
   ```bash
   git clone <repository-url>
   cd movie-api
   ```

2. Установите зависимости с помощью Poetry:
   ```bash
   poetry install
   ```

3. Настройте переменные окружения. Скопируйте `.env.example` в `.env` и заполните необходимые значения.

4. Запустите миграции базы данных:
   ```bash
   alembic upgrade head
   ```

## Запуск

Запустите приложение:
```bash
poetry run python src/main.py
```

API будет доступно по адресу: http://localhost:8000
