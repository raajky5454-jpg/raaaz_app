# create_db.py
import sqlite3
import time
from passlib.hash import bcrypt

DB = 'game.db'

def init():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    # users table
    c.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        balance REAL NOT NULL DEFAULT 0.0,
        last_accrual INTEGER NOT NULL
    )
    ''')
    # transactions
    c.execute('''
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        type TEXT NOT NULL, -- deposit, withdraw, interest
        amount REAL NOT NULL,
        timestamp INTEGER NOT NULL,
        note TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    ''')
    # admin (simple, single row)
    c.execute('''
    CREATE TABLE IF NOT EXISTS admin (
        id INTEGER PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL
    )
    ''')

    # create default admin if not exists
    c.execute('SELECT COUNT(*) FROM admin')
    if c.fetchone()[0] == 0:
        default_user = 'admin'
        default_pass = 'admin123'  # CHANGE THIS
        phash = bcrypt.hash(default_pass)
        c.execute('INSERT INTO admin (id, username, password_hash) VALUES (1, ?, ?)', (default_user, phash))
        print('Default admin created: username=admin password=admin123 (change immediately)')

    # commit
    conn.commit()
    conn.close()
    print('DB initialized:', DB)

if __name__ == '__main__':
    init()