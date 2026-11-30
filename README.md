# OrderFlow

OrderFlow — backend-сервис для просмотра заказов, каталога товаров и клиентов, формирования аналитических отчётов и импорта данных из Excel в фоновых задачах Celery.

**Быстрые ссылки:** [API-документация (Swagger)](http://localhost:8000/api/docs/) · [Админ-панель](http://localhost:8000/admin/)

## Возможности

- Просмотр категорий, товаров, клиентов, заказов и позиций заказа через read-only API.
- Просмотр и редактирование категорий, товаров и клиентов через Django Admin.
- Просмотр заказов и заданий импорта через Django Admin; заказы создаются импортом.
- Импорт данных из Excel с фоновой обработкой и отслеживанием статуса.
- Аналитика по заказам, популярным товарам и категориям.
- Интерактивная документация API (Swagger UI).
- Административная панель Django.

## Технологии

- Python 3.13+
- Django и Django REST Framework
- PostgreSQL
- Celery и Redis
- drf-spectacular
- Docker Compose

## Быстрый запуск через Docker Compose

Нужны Docker и Docker Compose.

1. Создайте локальный файл настроек из примера:

   ```powershell
   Copy-Item .env.example .env
   ```

2. В `.env` задайте `SECRET_KEY`. Для локальной разработки можно использовать случайную строку; не используйте демонстрационный ключ в production.

3. Запустите сервисы:

   ```bash
   docker compose up --build
   ```

4. В отдельном терминале примените миграции:

   ```bash
   docker compose exec web python manage.py migrate
   ```

5. При необходимости создайте пользователя административной панели:

   ```bash
   docker compose exec web python manage.py createsuperuser
   ```

После запуска приложение доступно по адресу `http://localhost:8000`. Compose поднимает PostgreSQL, Redis, Django web-сервис и Celery worker. Для остановки нажмите `Ctrl+C` или выполните `docker compose down`.

## Локальный запуск без Docker

Для локального запуска установите Python 3.13+, PostgreSQL и Redis. Создайте базу данных PostgreSQL, скопируйте `.env.example` в `.env` и укажите параметры подключения в `DB_*`, `REDIS_*` и `SECRET_KEY`.

Установите зависимости через [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Примените миграции и запустите Django:

```bash
uv run python manage.py migrate
uv run python manage.py runserver
```

В отдельном терминале запустите worker для фоновых задач импорта:

```bash
uv run celery -A config worker -l info
```

Создать администратора можно командой `uv run python manage.py createsuperuser`.

## Конфигурация

Настройки загружаются из `.env`. Полный перечень переменных приведён в `.env.example`.

| Переменная | Назначение | Значение по умолчанию |
| --- | --- | --- |
| `SECRET_KEY` | Секретный ключ Django; обязателен | — |
| `DEBUG` | Режим отладки Django | `False` |
| `ALLOWED_HOSTS` | Список разрешённых хостов через запятую | `localhost,127.0.0.1` |
| `DB_NAME` | Имя базы PostgreSQL | `orderflow` |
| `DB_USER` | Пользователь PostgreSQL | `postgres` |
| `DB_PASSWORD` | Пароль PostgreSQL | `postgres` |
| `DB_HOST` / `DB_PORT` | Хост и порт PostgreSQL | `localhost` / `5432` |
| `REDIS_HOST` / `REDIS_PORT` | Хост и порт Redis | `localhost` / `6379` |
| `REDIS_DB` | Redis DB для очереди Celery | `0` |
| `REDIS_RESULT_DB` | Redis DB для результатов задач | `1` |

В Docker Compose для web и worker используются хосты `db` и `redis`; эти значения задаются непосредственно в конфигурации Compose.

## API

Все основные маршруты API имеют префикс `/api/v1/`.

| Раздел | Маршрут |
| --- | --- |
| Категории | `/api/v1/catalog/categories/` |
| Товары | `/api/v1/catalog/products/` |
| Клиенты | `/api/v1/customers/` |
| Заказы | `/api/v1/orders/` |
| Позиции заказа | `/api/v1/orders/{id}/items/` |
| Загрузка Excel | `/api/v1/imports/upload/` |
| Пакеты импорта | `/api/v1/imports/` |
| Сводная аналитика | `/api/v1/analytics/summary/` |
| Популярные товары | `/api/v1/analytics/top-products/` |
| Отчёт по категориям | `/api/v1/analytics/categories/` |

OpenAPI-схема: `http://localhost:8000/api/schema/`

Эндпойнты каталога, клиентов и заказов доступны только для чтения; создание заказов выполняется импортом.

Файл импорта отправляется на `/api/v1/imports/upload/` как `multipart/form-data` вместе с обязательным заголовком `Idempotency-Key` длиной от 1 до 255 символов. Повторная отправка того же файла с тем же ключом возвращает существующее задание; использование ключа с другим содержимым приводит к ответу `409 Conflict`. Обработка выполняется Celery worker; состояние и счётчики задания можно проверить через API пакетов импорта.

## Структура проекта

```text
apps/
  analytics/  аналитические отчёты
  catalog/    категории и товары
  customers/  клиенты
  imports/    загрузка и обработка Excel
  orders/     заказы и позиции заказа
config/       настройки Django, URL и конфигурация Celery
data/         данные проекта
```

## Разработка

Команды Django выполняются через `uv run` или внутри контейнера `web`:

```bash
uv run python manage.py check
uv run python manage.py makemigrations
uv run python manage.py migrate
```

Тесты приложений:

```bash
uv run python manage.py test
```

## Примечание для production

Перед развёртыванием задайте уникальный `SECRET_KEY`, отключите `DEBUG`, настройте `ALLOWED_HOSTS`, защищённое хранение секретов, резервное копирование PostgreSQL и production-ready веб-сервер. Команда `runserver` предназначена для разработки.
