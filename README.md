# Справочник организаций API

REST API для управления справочником организаций, зданий и видов деятельности.

## Быстрый старт

### 1. Клонируем репозиторий

```bash
git clone <repository-url>
cd <project-directory>
```

### 2. Настраиваем окружение

Копируем пример конфига и редактируем:

```bash
cp .env.example .env
```

Меняем `API_KEY` на свой (можно сгенерировать):

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 3. Запускаем через Docker

```bash
docker-compose up -d --build
```

### 4. Применяем миграции

```bash
docker-compose exec app alembic upgrade head
```

### 5. Загружаем тестовые данные (опционально)

```bash
docker-compose exec app python scripts/seed_data.py
```

### 6. Проверяем работу

Swagger UI: http://localhost:8000/docs

```bash
curl http://localhost:8000/health
```

## Работа с API

### Авторизация

Все запросы требуют заголовок `X-API-Key`:

```bash
curl -X GET "http://localhost:8000/api/buildings" \
  -H "X-API-Key: your-api-key"
```

В Swagger UI нажмите "Authorize" и введите ваш API ключ.

### Примеры запросов

#### Создать здание

```bash
curl -X POST "http://localhost:8000/api/buildings" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "address": "г. Москва, ул. Ленина 1",
    "latitude": 55.751244,
    "longitude": 37.618423
  }'
```

#### Создать деятельность

```bash
curl -X POST "http://localhost:8000/api/activities" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{"name": "Еда", "parent_id": null}'
```

#### Создать организацию

```bash
curl -X POST "http://localhost:8000/api/organizations" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "ООО Рога и Копыта",
    "building_id": 1,
    "phones": ["8-923-666-13-13"],
    "activity_ids": [1]
  }'
```

#### Поиск в радиусе

```bash
curl -X POST "http://localhost:8000/api/organizations/search/by-radius" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "latitude": 55.751244,
    "longitude": 37.618423,
    "radius_km": 5.0
  }'
```

## Разработка


### Создание миграции

```bash
docker-compose exec app alembic revision --autogenerate -m "описание"
docker-compose exec app alembic upgrade head
```

### Логи

```bash
docker-compose logs -f app
```

### Остановка

```bash
docker-compose down
```

Полная очистка:

```bash
docker-compose down -v
```

## Структура

```
.
├── app/
│   ├── api/endpoints/
│   ├── core/
│   ├── db/
│   │   ├── cruds/
│   │   └── models/
│   ├── schemas/
│   └── services/
├── alembic/
├── scripts/
├── main.py
└── docker-compose.yml
```

## API Endpoints

### Buildings
- `POST /api/buildings` - Создать
- `GET /api/buildings` - Список
- `GET /api/buildings/{id}` - По ID

### Activities
- `POST /api/activities` - Создать
- `GET /api/activities/{id}` - По ID

### Organizations
- `POST /api/organizations` - Создать
- `GET /api/organizations/{id}` - По ID
- `GET /api/organizations/by-building/{id}` - По зданию
- `GET /api/organizations/by-activity/{id}` - По деятельности
- `GET /api/organizations/search/by-activity-tree/{id}` - По дереву
- `GET /api/organizations/search/by-name?name=текст` - Поиск
- `POST /api/organizations/search/by-radius` - В радиусе
- `POST /api/organizations/search/by-rectangle` - В области

## Стек

- FastAPI
- SQLAlchemy 2.0
- PostgreSQL
- Alembic
- Docker

