import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_path="horus.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._create_table()

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS errors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT,
                description TEXT,
                timestamp DATETIME,
                reported BOOLEAN DEFAULT 0
            )
        ''')
        self.conn.commit()

    def log_error(self, error_type, description):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO errors (type, description, timestamp) VALUES (?, ?, ?)",
            (error_type, description, datetime.now())
        )
        self.conn.commit()

    def is_error_reported(self, description):
        # Simple check to avoid spamming tickets for the same persistent error window
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id FROM errors WHERE description = ? AND timestamp > datetime('now', '-5 minutes')",
            (description,)
        )
        return cursor.fetchone() is not None

    def get_recent_errors(self, limit=20):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id, type, description, timestamp FROM errors ORDER BY timestamp DESC LIMIT ?",
            (limit,)
        )
        return cursor.fetchall()
