import sys
import os

# Add server/app to path to import data.db
sys.path.append(os.path.join(os.getcwd(), "server"))

try:
    from app.data.db import DatabaseManager
    print("Instantiating DatabaseManager...")
    db_manager = DatabaseManager()
    print(f"Database initialized. DB_FILE path: {db_manager.db_path}")
    if os.path.exists(db_manager.db_path):
        print(f"Verified: {db_manager.db_path} exists.")
    else:
        print(f"Error: {db_manager.db_path} does NOT exist after initialization.")
except Exception as e:
    print(f"An error occurred: {e}")
