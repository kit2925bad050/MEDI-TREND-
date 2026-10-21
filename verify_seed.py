import sqlite3
import os

db_path = "C:/Users/Admin/StudioProjects/MEDI-TREND-/server/app/data/medi_trend.db"

def verify():
    if not os.path.exists(db_path):
        print(f"DB file not found at {db_path}")
        return

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    print("--- Admin Users ---")
    cursor.execute("SELECT id, username, full_name, status FROM admin_users")
    for row in cursor.fetchall():
        print(dict(row))

    print("\n--- Doctors ---")
    cursor.execute("SELECT id, doctor_id, full_name, email, status FROM doctors")
    for row in cursor.fetchall():
        print(dict(row))

    print("\n--- System Metadata ---")
    cursor.execute("SELECT * FROM system_metadata")
    for row in cursor.fetchall():
        print(dict(row))

    conn.close()

if __name__ == "__main__":
    verify()
