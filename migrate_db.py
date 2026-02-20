import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "app.db"

def migrate_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute("ALTER TABLE users ADD COLUMN email_verified BOOLEAN DEFAULT 0")
        cursor.execute("ALTER TABLE users ADD COLUMN verification_code VARCHAR(6)")
        conn.commit()
        print("Миграция базы данных успешна!")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("Поля уже существуют!")
        else:
            print(f"Ошибка миграции: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_database()
