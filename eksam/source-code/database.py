import sqlite3
import hashlib
import datetime
import os
from config import get_config


app_config = get_config()


if app_config.DATABASE_TYPE == "sqlite":
    user_db_file_location = app_config.USER_DB
    note_db_file_location = app_config.NOTE_DB
    image_db_file_location = app_config.IMAGE_DB
    
    
    os.makedirs(os.path.dirname(user_db_file_location), exist_ok=True)
    
    
    def init_sqlite_db():
        
        conn = sqlite3.connect(user_db_file_location)
        c = conn.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS users (id TEXT PRIMARY KEY, pw TEXT);")
        
        c.execute("SELECT id FROM users WHERE id = 'ADMIN';")
        if not c.fetchone():
            c.execute("INSERT INTO users VALUES ('ADMIN', ?);", 
                     (hashlib.sha256('admin'.encode()).hexdigest(),))
        conn.commit()
        conn.close()
        
        
        conn = sqlite3.connect(note_db_file_location)
        c = conn.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS notes (userr TEXT, timestamp TEXT, note TEXT, note_id TEXT PRIMARY KEY);")
        conn.commit()
        conn.close()
        
        
        conn = sqlite3.connect(image_db_file_location)
        c = conn.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS images (uid TEXT PRIMARY KEY, owner TEXT, filename TEXT);")
        conn.commit()
        conn.close()
    
    
    init_sqlite_db()

else:
    
    try:
        import psycopg2
        from psycopg2 import pool
        
        
        pg_pool = pool.SimpleConnectionPool(
            1, 20,
            user=app_config.POSTGRES_USER,
            password=app_config.POSTGRES_PASSWORD,
            host=app_config.POSTGRES_HOST,
            port=app_config.POSTGRES_PORT,
            database=app_config.POSTGRES_DB
        )
        
        
        def init_postgres_db():
            conn = pg_pool.getconn()
            cur = conn.cursor()
            
            
            cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id TEXT PRIMARY KEY,
                    pw TEXT
                );
            """)
            
            
            cur.execute("SELECT id FROM users WHERE id = 'ADMIN';")
            if not cur.fetchone():
                cur.execute("INSERT INTO users VALUES ('ADMIN', %s);", 
                           (hashlib.sha256('admin'.encode()).hexdigest(),))
            
            
            cur.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    userr TEXT,
                    timestamp TEXT,
                    note TEXT,
                    note_id TEXT PRIMARY KEY
                );
            """)
            
            
            cur.execute("""
                CREATE TABLE IF NOT EXISTS images (
                    uid TEXT PRIMARY KEY,
                    owner TEXT,
                    filename TEXT
                );
            """)
            
            conn.commit()
            pg_pool.putconn(conn)
        
        
        init_postgres_db()
        
    except ImportError:
        print("psycopg2 not installed. Install it to use PostgreSQL in staging/production environments.")
        print("Falling back to SQLite for database operations.")
        
        
        user_db_file_location = app_config.USER_DB
        note_db_file_location = app_config.NOTE_DB
        image_db_file_location = app_config.IMAGE_DB

def get_db_connection(db_type):
    """Get database connection based on the configured database type"""
    if app_config.DATABASE_TYPE == "sqlite":
        if db_type == "user":
            return sqlite3.connect(user_db_file_location)
        elif db_type == "note":
            return sqlite3.connect(note_db_file_location)
        elif db_type == "image":
            return sqlite3.connect(image_db_file_location)
    else:
        
        return pg_pool.getconn()

def close_db_connection(conn, is_postgres=False):
    """Close database connection"""
    if is_postgres and app_config.DATABASE_TYPE != "sqlite":
        pg_pool.putconn(conn)
    else:
        conn.close()

def list_users():
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("user")
        c = conn.cursor()

        c.execute("SELECT id FROM users;")
        result = [x[0] for x in c.fetchall()]

        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        c.execute("SELECT id FROM users;")
        result = [x[0] for x in c.fetchall()]

        close_db_connection(conn, True)
    
    return result

def verify(id, pw):
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("user")
        c = conn.cursor()

        
        c.execute("SELECT pw FROM users WHERE id = ?;", (id,))
        row = c.fetchone()
        
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        
        c.execute("SELECT pw FROM users WHERE id = %s;", (id,))
        row = c.fetchone()
        
        close_db_connection(conn, True)
    
    if row:
        result = row[0] == hashlib.sha256(pw.encode()).hexdigest()
        return result
    return False

def delete_user_from_db(id):
    if app_config.DATABASE_TYPE == "sqlite":
         
        conn = get_db_connection("user")
        c = conn.cursor()
        c.execute("DELETE FROM users WHERE id = ?;", (id,))
        conn.commit()
        close_db_connection(conn)

        
        conn = get_db_connection("note")
        c = conn.cursor()
        c.execute("DELETE FROM notes WHERE userr = ?;", (id,))
        conn.commit()
        close_db_connection(conn)

        
        conn = get_db_connection("image")
        c = conn.cursor()
        c.execute("DELETE FROM images WHERE owner = ?;", (id,))
        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()
        
        
        c.execute("DELETE FROM users WHERE id = %s;", (id,))
        
        
        c.execute("DELETE FROM notes WHERE userr = %s;", (id,))
        
        
        c.execute("DELETE FROM images WHERE owner = %s;", (id,))
        
        conn.commit()
        close_db_connection(conn, True)

def add_user(id, pw):
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("user")
        c = conn.cursor()

        c.execute("INSERT INTO users values(?, ?)", 
                 (id.upper(), hashlib.sha256(pw.encode()).hexdigest()))
        
        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        c.execute("INSERT INTO users values(%s, %s)", 
                 (id.upper(), hashlib.sha256(pw.encode()).hexdigest()))
        
        conn.commit()
        close_db_connection(conn, True)

def read_note_from_db(id):
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("note")
        c = conn.cursor()

        
        c.execute("SELECT note_id, timestamp, note FROM notes WHERE userr = ?;", (id.upper(),))
        result = c.fetchall()

        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        
        c.execute("SELECT note_id, timestamp, note FROM notes WHERE userr = %s;", (id.upper(),))
        result = c.fetchall()

        conn.commit()
        close_db_connection(conn, True)

    return result

def match_user_id_with_note_id(note_id):
    
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("note")
        c = conn.cursor()

        
        c.execute("SELECT userr FROM notes WHERE note_id = ?;", (note_id,))
        row = c.fetchone()
        result = row[0] if row else None

        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        
        c.execute("SELECT userr FROM notes WHERE note_id = %s;", (note_id,))
        row = c.fetchone()
        result = row[0] if row else None

        conn.commit()
        close_db_connection(conn, True)

    return result

def write_note_into_db(id, note_to_write):
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("note")
        c = conn.cursor()

        current_timestamp = str(datetime.datetime.now())
        note_id = hashlib.sha1((id.upper() + current_timestamp).encode()).hexdigest()
        
        c.execute("INSERT INTO notes values(?, ?, ?, ?)", 
                 (id.upper(), current_timestamp, note_to_write, note_id))

        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        current_timestamp = str(datetime.datetime.now())
        note_id = hashlib.sha1((id.upper() + current_timestamp).encode()).hexdigest()
        
        c.execute("INSERT INTO notes values(%s, %s, %s, %s)", 
                 (id.upper(), current_timestamp, note_to_write, note_id))

        conn.commit()
        close_db_connection(conn, True)

def delete_note_from_db(note_id):
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("note")
        c = conn.cursor()

        c.execute("DELETE FROM notes WHERE note_id = ?;", (note_id,))

        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        c.execute("DELETE FROM notes WHERE note_id = %s;", (note_id,))

        conn.commit()
        close_db_connection(conn, True)

def image_upload_record(uid, owner, image_name, timestamp):
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("image")
        c = conn.cursor()

        c.execute("INSERT INTO images VALUES (?, ?, ?)", (uid, owner, image_name))

        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        c.execute("INSERT INTO images VALUES (%s, %s, %s)", (uid, owner, image_name))

        conn.commit()
        close_db_connection(conn, True)

def list_images_for_user(owner):
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("image")
        c = conn.cursor()

        
        c.execute("SELECT uid, filename, filename FROM images WHERE owner = ?", (owner,))
        result = c.fetchall()

        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        
        c.execute("SELECT uid, filename, filename FROM images WHERE owner = %s", (owner,))
        result = c.fetchall()

        conn.commit()
        close_db_connection(conn, True)

    return result

def match_user_id_with_image_uid(image_uid):
    
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("image")
        c = conn.cursor()

        
        c.execute("SELECT owner FROM images WHERE uid = ?;", (image_uid,))
        row = c.fetchone()
        result = row[0] if row else None

        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        
        c.execute("SELECT owner FROM images WHERE uid = %s;", (image_uid,))
        row = c.fetchone()
        result = row[0] if row else None

        conn.commit()
        close_db_connection(conn, True)

    return result

def delete_image_from_db(image_uid):
    if app_config.DATABASE_TYPE == "sqlite":
        
        conn = get_db_connection("image")
        c = conn.cursor()

        c.execute("DELETE FROM images WHERE uid = ?;", (image_uid,))

        conn.commit()
        close_db_connection(conn)
    else:
        
        conn = get_db_connection(None)
        c = conn.cursor()

        c.execute("DELETE FROM images WHERE uid = %s;", (image_uid,))

        conn.commit()
        close_db_connection(conn, True)







if __name__ == "__main__":
    print(list_users())
