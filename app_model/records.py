"""Simple SQLite CRUD operations for the event records."""
import pandas as pd

def get_records(conn, search_text=""):
    if search_text.strip():
        return pd.read_sql_query(
            "SELECT * FROM records WHERE place LIKE ? ORDER BY time DESC",
            conn, params=(f"%{search_text.strip()}%",)
        )
    return pd.read_sql_query("SELECT * FROM records ORDER BY time DESC", conn)

def add_record(conn, values):
    conn.execute(
        "INSERT INTO records (time, place, mag, mag_type, depth_km, significance, tsunami) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (values["time"], values["place"], values["mag"], values["mag_type"], values["depth_km"], values["significance"], values["tsunami"])
    )
    conn.commit()

def update_magnitude(conn, row_id, magnitude):
    cursor = conn.execute("UPDATE records SET mag = ? WHERE row_id = ?", (magnitude, row_id))
    conn.commit()
    return cursor.rowcount

def delete_record(conn, row_id):
    cursor = conn.execute("DELETE FROM records WHERE row_id = ?", (row_id,))
    conn.commit()
    return cursor.rowcount
