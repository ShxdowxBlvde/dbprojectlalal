## Структура проекта
- `create_tables.sql` — SQL-скрипт для создания таблиц `employees`, `customers`, `orders` и связей между ними
- `main.py` — скрипт на Python для парсинга CSV и загрузки данных в БД.
- `north_data/` — исходные данные в формате CSV

## Запуск проекта

1. Создайте базу данных `north` в PostgreSQL:
   ```sql
   CREATE DATABASE north;
   ```
2. Выполните SQL-скрипт из файла `create_tables.sql` (через `pgAdmin` или `psql`)
3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
4. Скопируйте `.env.example` в `.env` и укажите свои данные для подключения к PostgreSQL
5. Запустите скрипт загрузки:
   ```bash
   python main.py
   ```