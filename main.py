import csv
import os
from pathlib import Path
import psycopg2
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

def load_csv_to_db(cursor, file_path, query, add_id=False):
    """Читает CSV-файл и построчно загружает данные в таблицу PostgreSQL"""
    with open(file_path, mode='r', encoding='utf-8-sig', newline='') as file:
        reader = csv.reader(file, delimiter=',')
        next(reader)
        for idx, row in enumerate(reader, start=1):
            if not row:
                continue
            if add_id:
                row = [idx] + row
            cursor.execute(query, row)

def main():
    conn = psycopg2.connect(
        dbname=os.getenv('DB_NAME'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT')
    )

    try:
        with conn:
            with conn.cursor() as cur:
                load_csv_to_db(
                    cur,
                    BASE_DIR / 'north_data' / 'employees_data.csv',
                    'INSERT INTO employees VALUES (%s, %s, %s, %s, %s, %s)',
                    add_id=True
                )
                load_csv_to_db(
                    cur,
                    BASE_DIR / 'north_data' / 'customers_data.csv',
                    'INSERT INTO customers VALUES (%s, %s, %s)'
                )
                load_csv_to_db(
                    cur,
                    BASE_DIR / 'north_data' / 'orders_data.csv',
                    'INSERT INTO orders VALUES (%s, %s, %s, %s, %s)'
                )
        print("Данные успешно загружены в базу north")
    finally:
        conn.close()

if __name__ == '__main__':
    main()
