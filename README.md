# Movie API

REST API для управления фильмами, жанрами и рейтингами, построенное на фреймворке Litestar с использованием SQLAlchemy и PostgreSQL.

## Установка

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/yurokbrat/movie_api.git
   cd movie-api
   ```

2. Настройте переменные окружения. Скопируйте `.env.example` в `.env` и заполните необходимые значения.

3. Запустите контейнеры:
   ```bash
   docker-compose up -d
   ```

4. Выполните миграции базы данных:
   ```bash
   docker-compose exec -t api alembic upgrade head
   ```

5. Новую миграцию можно создать при помощи команды:

   ```bash
    docker-compose exec -t api alembic revision --autogenerate -m "comment"
   ```

API будет доступно по адресу: http://localhost:8000
