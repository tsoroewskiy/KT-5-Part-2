# Блог с авторизацией на FastAPI

Веб-приложение — блог с авторизацией. Реализует задания 1.1–2.4 из практического задания КТ_FastAPI_2.

## Технологический стек

- **FastAPI** — роуты и обработка форм
- **SQLAlchemy** — ORM, SQLite база данных
- **Jinja2** — HTML-шаблоны
- **passlib / bcrypt** — хеширование паролей
- **Starlette SessionMiddleware** — сессии в cookie

## Структура проекта

```
blog_project/
├── main.py                  # Точка входа
├── requirements.txt
└── app/
    ├── __init__.py
    ├── database.py          # SQLAlchemy engine и get_db
    ├── models.py            # Модели User и Post
    ├── auth.py              # get_current_user, hash/verify password
    ├── routers/
    │   ├── __init__.py
    │   ├── auth.py          # /register, /login, /logout
    │   └── posts.py         # CRUD постов
    └── templates/
        ├── base.html
        ├── index.html
        ├── login.html
        ├── register.html
        ├── post_detail.html
        └── post_form.html
```

## Установка и запуск

```bash
# Установить зависимости
pip install -r requirements.txt

# Запустить приложение
uvicorn main:app --reload
```

Открыть в браузере: http://127.0.0.1:8000

## Функциональность

### Задание 1 — Фундамент
- **1.1** Модели `User` (id, username, hashed_password) и `Post` (id, title, body, created_at, author_id)
- **1.2** Регистрация `/register` с хешированием пароля через bcrypt, обработка дублирующегося username
- **1.3** Вход `/login`, выход `/logout` с сессиями
- **1.4** Главная `/` — список всех постов, имя пользователя в шапке или ссылки «Войти / Регистрация»

### Задание 2 — Функциональность
- **2.1** Создание поста `/posts/new` — только для авторизованных
- **2.2** Страница поста `/posts/{id}` — 404 если не найден, кнопки редактирования/удаления для автора
- **2.3** Редактирование `/posts/{id}/edit` — только автор, иначе 403
- **2.4** Удаление `/posts/{id}/delete` — только автор, редирект на главную
