import sqlite3
from datetime import datetime


DATABASE_FILE = "data/events.db"


def create_database():
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            event_type TEXT NOT NULL,
            severity TEXT NOT NULL DEFAULT 'INFO',
            file_path TEXT NOT NULL
        )
    """)

    cursor.execute("PRAGMA table_info(security_events)")
    columns = [column[1] for column in cursor.fetchall()]

    if "severity" not in columns:
        cursor.execute("""
            ALTER TABLE security_events
            ADD COLUMN severity TEXT NOT NULL DEFAULT 'INFO'
        """)

    connection.commit()
    connection.close()


def save_event(event_type, severity, file_path):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO security_events (
            timestamp,
            event_type,
            severity,
            file_path
        )
        VALUES (?, ?, ?, ?)
    """, (
        timestamp,
        event_type,
        severity,
        file_path
    ))

    connection.commit()
    connection.close()