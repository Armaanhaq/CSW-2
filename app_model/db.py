"""SQLite connection, user table and starter event records."""
from pathlib import Path
import sqlite3
import csv

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "DATA" / "app.db"
RAW_CSV = BASE_DIR / "DATA" / "earthquakes_raw.csv"

def connect_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE COLLATE NOCASE,
        password_hash TEXT NOT NULL
    )""")
    connection.execute("""CREATE TABLE IF NOT EXISTS records (
        row_id INTEGER PRIMARY KEY AUTOINCREMENT,
        time TEXT NOT NULL,
        place TEXT NOT NULL,
        mag REAL NOT NULL,
        mag_type TEXT,
        depth_km REAL,
        significance INTEGER,
        tsunami INTEGER DEFAULT 0
    )""")
    count = connection.execute("SELECT COUNT(*) FROM records").fetchone()[0]
    if count == 0 and RAW_CSV.exists():
        with RAW_CSV.open("r", encoding="utf-8", newline="") as source:
            rows = csv.DictReader(source)
            connection.executemany(
                "INSERT INTO records (time, place, mag, mag_type, depth_km, significance, tsunami) VALUES (?, ?, ?, ?, ?, ?, ?)",
                [(r["time"], r["place"], float(r["mag"]), r["mag_type"], float(r["depth_km"]), int(r["significance"]), int(r["tsunami"])) for r in rows]
            )
    connection.commit()
    return connection
