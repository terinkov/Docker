import pandas as pd
import MySQLdb
import os
import time

# Получение настроек из переменных окружения
DB_HOST = os.environ.get('DB_HOST', 'db')
DB_USER = os.environ.get('DB_USER', 'app_user')
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'app_password_secret')
DB_NAME = os.environ.get('DB_NAME', 'ServiceDB')

def wait_for_db(host, user, password, db_name):
    """Ожидание готовности БД."""
    print("Ожидание подключения к БД...")
    try:
        db = MySQLdb.connect(host=host, user=user, passwd=password, db=db_name)
        db.close()
        print("База данных готова.")
        return True
    except MySQLdb.Error as e:
        print(f"Попытка подключения к базе: Ошибка подключения: {e}")
    return False

def setup_and_fill_db():
    """Создание таблицы и заполнение данными."""
    if not wait_for_db(DB_HOST, DB_USER, DB_PASSWORD, DB_NAME):
        print("Ошибка: БД не готова. Выход.")
        return

    try:
        # Подключение к БД
        db = MySQLdb.connect(host=DB_HOST, user=DB_USER, passwd=DB_PASSWORD, db=DB_NAME)
        cursor = db.cursor()
        
        # 1. Удаление/Создание таблицы
        print("Создание таблицы 'data'...")
        cursor.execute("DROP TABLE IF EXISTS data")
        create_table_sql = """
        CREATE TABLE data (
            name VARCHAR(255) NOT NULL,
            age INT NOT NULL
        )
        """
        cursor.execute(create_table_sql)
        
        # 2. Заполнение данными из CSV
        df = pd.read_csv('data.csv')
        print(f"Загрузка {len(df)} записей...")
        
        insert_sql = "INSERT INTO data (name, age) VALUES (%s, %s)"
        for index, row in df.iterrows():
            cursor.execute(insert_sql, (row['name'], int(row['age'])))

        db.commit()
        print("База данных успешно заполнена.")
        
    except Exception as e:
        print(f"Критическая ошибка при работе с БД: {e}")
    finally:
        if 'db' in locals() and db:
            db.close()

if __name__ == "__main__":
    setup_and_fill_db()