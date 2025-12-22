import sqlite3
import os

os.makedirs("data", exist_ok=True)
con = sqlite3.connect("data/database.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    timestamp TEXT,
    period TEXT,
    systolic INTEGER,
    diastolic INTEGER,
    map_val REAL,
    medication_phase TEXT,
    note TEXT,
    puls INTEGER
)
""")

con.commit()
con.close()
print("✅ Tom database opprettet.")
