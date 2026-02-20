import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "app.db"

def migrate_to_simple():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        # Удаляем старую таблицу если она существует
        cursor.execute("DROP TABLE IF EXISTS users")
        
        # Создаем новую простую таблицу
        cursor.execute("""
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username VARCHAR(80) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL
            )
        """)
        
        conn.commit()
        print("База данных успешно обновлена до простой версии!")
    except Exception as e:
        print(f"Ошибка миграции: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_to_simple()
