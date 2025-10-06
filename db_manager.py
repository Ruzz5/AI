import sqlite3
from datetime import datetime

class DBManager:
    def __init__(self, db_path="mood.db"):
        self.db_path = db_path
        self.create_db()

    def create_db(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS mood_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                mood TEXT,
                symptoms TEXT,
                notes TEXT
            )
        """)
        conn.commit()
        conn.close()

    def save_entry(self, mood, symptoms_list, notes):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        symptoms_text = ", ".join(symptoms_list) if symptoms_list else "(None)"
        if not notes:
            notes = "(No additional notes)"
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("INSERT INTO mood_entries (timestamp, mood, symptoms, notes) VALUES (?, ?, ?, ?)",
                  (timestamp, mood, symptoms_text, notes))
        conn.commit()
        conn.close()

    def load_entries(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT timestamp, mood, symptoms, notes FROM mood_entries ORDER BY id DESC")
        rows = c.fetchall()
        conn.close()
        return rows
