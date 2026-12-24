import json
import sqlite3
from contextlib import closing

from src.config import DB_NAME


def init_db(db_name=DB_NAME):
    with closing(sqlite3.connect(db_name)) as conn, conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS queries (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   question TEXT NOT NULL,
                   answer TEXT NOT NULL,
                   sources TEXT NOT NULL,
                   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
               )"""
        )


def save_query(question, answer, sources, db_name=DB_NAME):
    with closing(sqlite3.connect(db_name)) as conn, conn:
        conn.execute(
            "INSERT INTO queries (question, answer, sources) VALUES (?, ?, ?)",
            (question, answer, json.dumps(sources, ensure_ascii=False)),
        )


def get_history(limit=20, db_name=DB_NAME):
    with closing(sqlite3.connect(db_name)) as conn:
        rows = conn.execute(
            "SELECT question, answer, sources FROM queries ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [(q, a, json.loads(s)) for q, a, s in rows]
