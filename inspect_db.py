import os
import sqlite3
import json
import time

# Mocking the path logic from db.py
DB_FILE = os.path.join("server", "app", "data", "medi_trend.db")

def inspect():
    print(f"Checking for database at: {DB_FILE}")
    if not os.path.exists(DB_FILE):
        print("SQLite database file not found at expected path.")
        # Check temp dir as well
        import tempfile
        temp_db = os.path.join(tempfile.gettempdir(), "medi_trend.db")
        print(f"Checking temp database at: {temp_db}")
        if os.path.exists(temp_db):
            DB_FILE_ACTUAL = temp_db
        else:
            print("No SQLite database found.")
            return
    else:
        DB_FILE_ACTUAL = DB_FILE

    print(f"Using database: {DB_FILE_ACTUAL}")
    try:
        conn = sqlite3.connect(DB_FILE_ACTUAL)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        print("\n--- Admin Users ---")
        cursor.execute("SELECT id, username, full_name, email, status, must_change_password FROM admin_users")
        for row in cursor.fetchall():
            print(dict(row))

        print("\n--- Doctors ---")
        cursor.execute("SELECT doctor_id, full_name, email, status FROM doctors")
        for row in cursor.fetchall():
            print(dict(row))

        print("\n--- Staff ---")
        cursor.execute("SELECT staff_id, full_name, email, status FROM staff")
        for row in cursor.fetchall():
            print(dict(row))

        print("\n--- Active Sessions (last 5) ---")
        cursor.execute("SELECT token, user_id, role, created_at, expires_at, is_revoked FROM active_sessions ORDER BY created_at DESC LIMIT 5")
        for row in cursor.fetchall():
            print(dict(row))

        conn.close()
    except Exception as e:
        print(f"Error inspecting database: {e}")

if __name__ == "__main__":
    print(f"DATABASE_URL env: {os.environ.get('DATABASE_URL')}")
    inspect()
