from flask import Flask, jsonify
import MySQLdb
import os

app = Flask(__name__)

# Настройки БД
DB_HOST = os.environ.get('DB_HOST', 'db')
DB_USER = os.environ.get('DB_USER', 'app_user')
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'app_password_secret')
DB_NAME = os.environ.get('DB_NAME', 'ServiceDB')

def get_db_connection():
    """Устанавливает соединение с БД."""
    return MySQLdb.connect(host=DB_HOST, user=DB_USER, passwd=DB_PASSWORD, db=DB_NAME)

@app.route('/', methods=['GET'])
def get_data():
    """Возвращает все данные из таблицы 'data'."""
    data_list = []
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT name, age FROM data")
        
        # Преобразование результатов в список словарей
        for (name, age) in cursor.fetchall():
            data_list.append({"name": name, "age": age})

        db.close()
        return jsonify(data_list), 200
    except Exception as e:
        # В случае ошибки подключения или запроса
        print(f"Database error: {e}")
        return jsonify({"error": "Cannot connect to database or query failed."}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Проверка состояния сервера."""
    return jsonify({"status": "OK"}), 200

@app.errorhandler(404)
def not_found(error):
    """Обработка ошибки 404."""
    return jsonify({"error": "Not Found"}), 404

if __name__ == '__main__':
    # Запуск Flask на порту 8000
    app.run(host='0.0.0.0', port=8000)