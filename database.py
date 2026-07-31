import sqlite3
from constants import DB_PATH
from config import logger

def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS history (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                city TEXT NOT NULL,
                                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                              )''')
            cursor.execute('''CREATE TABLE IF NOT EXISTS favorites (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                city TEXT NOT NULL UNIQUE,
                                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                              )''')
            cursor.execute('''CREATE TABLE IF NOT EXISTS settings (
                                key TEXT PRIMARY KEY,
                                value TEXT
                              )''')
            conn.commit()
    except Exception as e:
        logger.error(f"Database init error: {e}")

def get_setting(key, default=None):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT value FROM settings WHERE key=?", (key,))
            row = cursor.fetchone()
            return row[0] if row else default
    except Exception as e:
        logger.error(f"Error getting setting {key}: {e}")
        return default

def set_setting(key, value):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (key, str(value)))
            conn.commit()
    except Exception as e:
        logger.error(f"Error setting {key}: {e}")

def add_history(city):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO history (city) VALUES (?)", (city,))
            conn.commit()
    except Exception as e:
        logger.error(f"Error adding history {city}: {e}")
        
def get_history():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT city, timestamp FROM history ORDER BY timestamp DESC LIMIT 50")
            return cursor.fetchall()
    except Exception as e:
        logger.error(f"Error getting history: {e}")
        return []
        
def clear_history():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM history")
            conn.commit()
    except Exception as e:
        logger.error(f"Error clearing history: {e}")

def add_favorite(city):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT OR IGNORE INTO favorites (city) VALUES (?)", (city,))
            conn.commit()
    except Exception as e:
        logger.error(f"Error adding favorite {city}: {e}")

def remove_favorite(city):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM favorites WHERE city=?", (city,))
            conn.commit()
    except Exception as e:
        logger.error(f"Error removing favorite {city}: {e}")

def get_favorites():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT city FROM favorites ORDER BY timestamp DESC")
            return [row[0] for row in cursor.fetchall()]
    except Exception as e:
        logger.error(f"Error getting favorites: {e}")
        return []

def is_favorite(city):
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT 1 FROM favorites WHERE city=?", (city,))
            return cursor.fetchone() is not None
    except Exception as e:
        logger.error(f"Error checking favorite {city}: {e}")
        return False

def clear_all_settings():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM settings")
            conn.commit()
    except Exception as e:
        logger.error(f"Error clearing settings: {e}")

