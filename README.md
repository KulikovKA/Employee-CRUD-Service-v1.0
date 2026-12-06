
# Employee CRUD Service v1.0

Учебный REST API для управления сотрудниками компании, разработанный на Python с использованием FastAPI, SQLAlchemy и PostgreSQL.

## Возможности

- Создание сотрудников.
- Получение списка сотрудников.
- Получение сотрудника по ID.
- Частичное обновление данных сотрудника.
- Удаление сотрудников.
- Валидация входных данных.
- Контроль уникальности электронной почты.
- Обработка ошибок и управление транзакциями.
- Автоматическое создание отсутствующих таблиц при запуске.

## Технологический стек

- Python 3.11
- FastAPI
- Uvicorn
- Pydantic
- SQLAlchemy 2.x
- PostgreSQL
- Psycopg 3
- Swagger UI

## Структура проекта

```text
employee-crud-service/
├── main.py           # FastAPI и REST API
├── database.py       # Подключение к БД и управление сессиями
├── models.py         # SQLAlchemy ORM-модели
├── schemas.py        # Pydantic-схемы
├── requirements.txt  # Зависимости проекта
├── .gitignore        # Исключения Git
└── README.md         # Документация
```

## REST API

| Метод | Эндпоинт | Описание |
|-------|----------|----------|
| POST | /employees | Создание сотрудника |
| GET | /employees | Получение всех сотрудников |
| GET | /employees/{employee_id} | Получение сотрудника по ID |
| PATCH | /employees/{employee_id} | Частичное обновление |
| DELETE | /employees/{employee_id} | Удаление сотрудника |

## Модель данных

| Поле | Тип | Ограничения |
|------|-----|-------------|
| id | Integer | Primary Key, Auto Increment |
| first_name | String | NOT NULL |
| last_name | String | NOT NULL |
| email | String | NOT NULL, UNIQUE |
| position | String | NOT NULL |
| department | String | NOT NULL |
| salary | Numeric(12, 2) | NOT NULL, >= 0 |
| created_at | Timestamp with time zone | DEFAULT NOW() |

## Установка и запуск

### 1. Клонирование репозитория

```powershell
git clone https://github.com/KulikovKA/Employee-CRUD-Service-v1.0.git
cd Employee-CRUD-Service-v1.0
```

### 2. Создание виртуального окружения

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Установка зависимостей

```powershell
python -m pip install -r requirements.txt
```

### 4. Настройка PostgreSQL

Необходимо установить PostgreSQL и запустить сервер базы данных.

Подключение к PostgreSQL:

```powershell
psql -U postgres -h localhost
```

Создание пользователя:

```sql
CREATE USER employee_user WITH LOGIN;
```

Установка пароля:

```sql
\password employee_user
```

Создание базы данных:

```sql
CREATE DATABASE employee_crud OWNER employee_user;
```

Выход из PostgreSQL:

```sql
\q
```

Если пользователь и база данных уже созданы, этот шаг можно пропустить.

### 5. Настройка переменной окружения

В PowerShell необходимо задать строку подключения:

```powershell
$env:DATABASE_URL = "postgresql+psycopg://employee_user:your_password@localhost:5432/employee_crud"
```

Вместо `your_password` необходимо указать пароль пользователя PostgreSQL. Специальные символы в пароле должны быть URL-кодированы.

Переменная окружения доступна в текущей сессии терминала. Реальные пароли не должны храниться в исходном коде и Git.

### 6. Запуск приложения

```powershell
python -m uvicorn main:app --reload
```

## Документация API

После запуска приложения доступны:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI: http://127.0.0.1:8000/openapi.json

## Пример создания сотрудника

POST /employees

```json
{
    "first_name": "Ivan",
    "last_name": "Ivanov",
    "email": "ivan.ivanov@example.com",
    "position": "ML Engineer",
    "department": "AI",
    "salary": 150000
}
```

## Пример обновления сотрудника

PATCH /employees/1

```json
{
    "salary": 180000,
    "position": "Senior ML Engineer"
}
```

При частичном обновлении изменяются только переданные поля.

## HTTP-коды

| Код | Описание |
|-----|----------|
| 200 | Успешное получение или обновление |
| 201 | Сотрудник создан |
| 204 | Сотрудник удалён |
| 404 | Сотрудник не найден |
| 409 | Email уже используется |
| 422 | Ошибка валидации |

## Тестирование

Ручное тестирование выполняется через Swagger UI.

Проверяемые сценарии:

- Работа всех пяти эндпоинтов.
- Создание и обновление сотрудников.
- Обработка дублирующихся email.
- Валидация электронной почты и зарплаты.
- Запрет изменения ID и даты создания.
- Обработка несуществующих сотрудников.
- Корректность частичного обновления.
- Сохранение данных после перезапуска приложения.

## Особенности реализации

- Синхронный SQLAlchemy ORM.
- Dependency Injection для управления сессиями.
- Валидация данных с помощью Pydantic.
- Rollback при ошибках транзакций.
- Автоматическое освобождение ресурсов сессии.
- Хранение конфигурации подключения в переменной окружения.

## Ограничения текущей версии

Проект предназначен для локального обучения.

В текущей версии отсутствуют авторизация, миграции базы данных, контейнеризация и автоматизированные тесты.

## Автор

Kirill Kulikov
