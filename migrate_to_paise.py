# migrate_to_paise.py
import sqlite3
from decimal import Decimal, ROUND_HALF_UP
DB = 'game.db'

def ensure_column(conn, name, definition):
    c = conn.cursor()
    # Try a harmless select to see if column exists
    try:
        c.execute(f"SELECT {name} FROM users LIMIT 1")
    except Exception:
        c.execute(f"ALTER TABLE users ADD COLUMN {definition}")

def main():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()

    # Ensure balance_paise column exists
    try:
        c.execute("SELECT balance_paise FROM users LIMIT 1")
    except Exception:
        c.execute("ALTER TABLE users ADD COLUMN balance_paise INTEGER NOT NULL DEFAULT 0")
        print("Added column balance_paise")

    # Ensure last_accrual exists
    try:
        c.execute("SELECT last_accrual FROM users LIMIT 1")
    except Exception:
        c.execute("ALTER TABLE users ADD COLUMN last_accrual INTEGER NOT NULL DEFAULT 0")
        print("Added column last_accrual")

    # Migrate values from old 'balance' float if present
    rows = c.execute("SELECT id, balance FROM users").fetchall()
    for r in rows:
        try:
            bal = r['balance']
            if bal is None:
                bal = 0.0
        except Exception:
            bal = 0.0
        # convert rupees float → paise int using Decimal rounding half up
        dec = Decimal(str(bal)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        paise = int((dec * 100).to_integral_value(rounding=ROUND_HALF_UP))
        c.execute("UPDATE users SET balance_paise = ? WHERE id = ?", (paise, r['id']))
    conn.commit()
    print("Migrated balances to paise for", len(rows), "users")

    conn.close()

if __name__ == '__main__':
    main()