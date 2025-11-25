import sqlite3
from pathlib import Path
DB_PATH = Path("cricbuzz_livestats.db")
def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)
