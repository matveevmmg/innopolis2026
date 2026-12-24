import sqlite3
import pandas as pd
from datetime import datetime
import os

DB_PATH = "data/app_data.db"

def init_db():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Таблица истории рекомендаций
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT,
            result TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Таблица пользовательской базы знаний (для "обновления данных модели")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS custom_knowledge (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT,
            book_info TEXT,
            added_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_recommendation(topic, result):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO recommendations (topic, result) VALUES (?, ?)", (topic, result))
    conn.commit()
    conn.close()

def get_all_recommendations():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM recommendations ORDER BY timestamp DESC", conn)
    conn.close()
    return df

def add_custom_knowledge(topic, book_info):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO custom_knowledge (topic, book_info) VALUES (?, ?)", (topic, book_info))
    conn.commit()
    conn.close()

def get_custom_knowledge():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM custom_knowledge ORDER BY added_at DESC", conn)
    conn.close()
    return df

def get_knowledge_context(topic):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT book_info FROM custom_knowledge WHERE topic LIKE ?", (f"%{topic}%",))
    rows = cursor.fetchall()
    conn.close()
    if rows:
        return "Учти следующие дополнительные данные от пользователя: " + " | ".join([row[0] for row in rows])
    return ""

# Инициализация БД при импорте
init_db()
