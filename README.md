# Notes API (FastAPI + PostgreSQL)

Простой и быстрый REST API сервис для управления заметками с сохранением данных в PostgreSQL.

## 🚀 Быстрый старт

### 1. Клонирование и настройка окружения

Склонируйте репозиторий и перейдите в папку с проектом:
```bash
git clone https://github.com/vladislav07070/web-http-lab.git
cd web-http-lab
```

Создайте и активируйте виртуальное окружение:
```bash
python -m venv .venv

# Windows (PowerShell):
.venv\Scripts\Activate.ps1

# Linux / macOS / Git Bash:
source .venv/bin/activate
```

Установите зависимости:
```bash
pip install -r requirements.txt
```

### 2. Настройка базы данных

1. Убедитесь, что сервер **PostgreSQL** запущен.
2. Создайте пустую базу данных `web_http_lab_db`.
3. Накатите схему таблиц из файла `schema.sql`:
   ```bash
   psql -U postgres -d web_http_lab_db -f schema.sql
   ```
4. Создайте файл `.env` в корне проекта и укажите данные для подключения к вашей БД:
   ```env
   DATABASE_URL=postgresql://<username>:<password>@localhost:5432/web_http_lab_db
   ```

### 3. Запуск сервера

Запустите приложение с помощью Uvicorn:
```bash
uvicorn main:app --reload
```

После запуска сервис будет доступен по адресу `http://127.0.0.1:8000`.  
Интерактивная документация **Swagger UI** для тестирования запросов: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🛠 Доступные эндпоинты

| Метод | Эндпоинт | Описание |
| :--- | :--- | :--- |
| `GET` | `/` | Главная страница с приветствием |
| `GET` | `/hello` | Приветствие от Notes API |
| `GET` | `/health` | Проверка работоспособности сервиса (Healthcheck) |
| `GET` | `/notes` | Получить список всех заметок |
| `POST` | `/notes` | Создать новую заметку |
| `GET` | `/notes/{note_id}` | Получить конкретную заметку по её `id` |

---

## 📝 Примеры работы с API

### Создание заметки
`POST /notes`

**Тело запроса:**
```json
{
  "title": "Купить продукты",
  "content": "Молоко, хлеб, яйца"
}
```

**Ответ (`201 Created`):**
```json
{
  "id": 1,
  "title": "Купить продукты",
  "content": "Молоко, хлеб, яйца"
}
```

---

### Получение списка заметок
`GET /notes`

**Ответ (`200 OK`):**
```json
[
  {
    "id": 1,
    "title": "Купить продукты",
    "content": "Молоко, хлеб, яйца"
  }
]
```

---

### Получение заметки по ID
`GET /notes/1`

**Ответ (`200 OK`):**
```json
{
  "id": 1,
  "title": "Купить продукты",
  "content": "Молоко, хлеб, яйца"
}
```

**Если заметка не найдена (`GET /notes/999` — `404 Not Found`):**
```json
{
  "detail": "Note not found"
}
```
