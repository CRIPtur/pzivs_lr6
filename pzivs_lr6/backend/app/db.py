import os
import sqlite3
from pathlib import Path

DB_PATH = Path(os.environ.get("USERS_DB", Path(__file__).resolve().parents[1] / "users.db"))


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Створює таблицю users, якщо її ще немає."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            login    TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,   -- хеш SHA-256 (hex)
            salt     TEXT NOT NULL    -- випадкова сіль (hex)
        );
        """
    )
    conn.commit()
    conn.close()
