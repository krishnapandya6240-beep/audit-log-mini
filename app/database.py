
import os
import sqlite3

DB_PATH = os.getenv("DB_PATH", "events.db")

def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)
