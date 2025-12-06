# db.py
import sqlite3
from datetime import datetime


class SentimentDatabase:
    def __init__(self, db_path="sentiment.db"):
        self.db_path = db_path
        self._init_table()

    def _init_table(self):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        # Thêm cột timestamp
        cur.execute("""
            CREATE TABLE IF NOT EXISTS sentiment_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text_input TEXT,
                clean_text TEXT,
                sentiment TEXT,
                score REAL,
                timestamp TEXT 
            )
        """)
        conn.commit()
        conn.close()

    def save(self, text_input, clean_text, sentiment, score):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cur.execute(
            "INSERT INTO sentiment_log (text_input, clean_text, sentiment, score, timestamp) VALUES (?, ?, ?, ?, ?)",
            (text_input, clean_text, sentiment, score, current_time)
        )
        conn.commit()
        conn.close()

    def get_history(self):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("SELECT text_input, sentiment, score, timestamp FROM sentiment_log ORDER BY id DESC LIMIT 50")
        rows = cur.fetchall()
        conn.close()
        return rows

    # Hàm xóa toàn bộ lịch sử
    def clear_history(self):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("DELETE FROM sentiment_log")
        conn.commit()
        conn.close()