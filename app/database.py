import sqlite3
from datetime import datetime

DB_NAME = "logs.db"


def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS api_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request TEXT,
            response TEXT,
            turnaround_ms REAL,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def log_request_response(request, response, turnaround_ms):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO api_logs (request, response, turnaround_ms, created_at)
        VALUES (?, ?, ?, ?)
    """, (
        str(request),
        str(response),
        turnaround_ms,
        datetime.utcnow().isoformat()
    ))

    conn.commit()
    conn.close()
