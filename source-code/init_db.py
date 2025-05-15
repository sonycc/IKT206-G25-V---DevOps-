"""
Script to initialize the SQLite databases for development environment.
This will create the necessary database files and tables if they don't exist.
"""
import os
from config import get_config
import sqlite3
import hashlib


config = get_config()

def init_sqlite_db():
    """Initialize SQLite databases for development"""
    
    db_dir = os.path.dirname(config.USER_DB)
    os.makedirs(db_dir, exist_ok=True)
    
    
    conn = sqlite3.connect(config.USER_DB)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (id TEXT PRIMARY KEY, pw TEXT);")
    
    
    c.execute("SELECT id FROM users WHERE id = 'ADMIN';")
    if not c.fetchone():
        c.execute("INSERT INTO users VALUES ('ADMIN', ?);",
                 (hashlib.sha256('admin'.encode()).hexdigest(),))
        print("Admin user created. Username: ADMIN, Password: admin")
    else:
        print("Admin user already exists")
        
    conn.commit()
    conn.close()
    
    
    conn = sqlite3.connect(config.NOTE_DB)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS notes (user TEXT, timestamp TEXT, note TEXT, note_id TEXT PRIMARY KEY);")
    conn.commit()
    conn.close()
    
    
    conn = sqlite3.connect(config.IMAGE_DB)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS images (uid TEXT PRIMARY KEY, owner TEXT, filename TEXT);")
    conn.commit()
    conn.close()
    
    print(f"Database initialization complete. SQLite databases are stored in '{db_dir}'")

if __name__ == "__main__":
    
    if config.ENV == "development":
        init_sqlite_db()
    else:
        print(f"Current environment is {config.ENV}, not initializing SQLite databases.")
