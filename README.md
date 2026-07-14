# Simple Blog API

REST API для блога на Django/DRF с PostgreSQL и Swagger.

## 🚀 Как запустить

```bash
# 1. Клонировать и зайти в папку
git clone <ссылка_на_репозиторий>
cd blog_api

# 2. Создать и активировать виртуальное окружение
python -m venv .venv
# Для Windows:
.venv\Scripts\activate
# Для Linux/macOS:
source .venv/bin/activate

# 3. Установить зависимости
pip install -r requirements.txt


4. Настройка базы данных
Создайте файл .env в корне проекта:

SECRET_KEY=секретный_ключ_django
NAME_DB=имя_базы_данных
USER_DB=пользователь_бд
PASSWORD_DB=пароль_бд
HOST_DB=localhost
PORT_DB=5432


5. Запуск проекта
python manage.py migrate
python manage.py runserver
Swagger-документация со всеми эндпоинтами доступна по адресу:

👉 http://127.0.0.1:8000/swagger/