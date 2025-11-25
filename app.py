# app.py
from flask import Flask, render_template, request, redirect, session, url_for, flash, jsonify
import sqlite3, time, math
from passlib.hash import bcrypt
from functools import wraps

DB = 'game.db'
INTERVAL_SECONDS = 2 * 3600  # 2 hours
INTEREST_RATE = 0.01  # 1% each interval

app = Flask(__name__)
app.secret_key = 'replace_this_with_random_secret'  # change in production

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'admin_id' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

def apply_interest_to_user_row(conn, user_row, now=None, record_transactions=True):
    """Apply pending interest to a single user row and optionally write transaction."""
    if now is None:
        now = int(time.time())
    user_id = user_row['id']
    balance = float(user_row['balance'])
    last = int(user_row['last_accrual'])
    elapsed = now - last
    periods = elapsed // INTERVAL_SECONDS
    if periods <= 0:
        return 0.0  # nothing applied
    multiplier = (1.0 + INTEREST_RATE) ** periods
    new_balance = balance * multiplier
    interest_amount = new_balance - balance
    # update DB
    new_last = last + periods * INTERVAL_SECONDS
    c = conn.cursor()
    c.execute('UPDATE users SET balance = ?, last_accrual = ? WHERE id = ?', (new_balance, new_last, user_id))
    if record_transactions and interest_amount > 0:
        c.execute('INSERT INTO transactions (user_id, type, amount, timestamp, note) VALUES (?, ?, ?, ?, ?)',
                  (user_id, 'interest', round(interest_amount, 8), now, f'Applied {periods} periods (1% each)'))
    conn.commit()
    return interest_amount

def apply_interest_all(record_transactions=True):
    conn = get_db()
    c = conn.cursor()
    now = int(time.time())
    c.execute('SELECT * FROM users')
    rows = c.fetchall()
    total_interest = 0.0
    for r in rows:
        amt = apply_interest_to_user_row(conn, r, now=now, record_transactions=record_transactions)
        total_interest += amt
    conn.close()
    return total_interest

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

# ---- User auth ----
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        if not username or not password:
            flash('Enter username and password')
            return redirect(url_for('register'))
        ph = bcrypt.hash(password)
        conn = get_db()
        c = conn.cursor()
        try:
            now = int(time.time())
            c.execute('INSERT INTO users (username, password_hash, balance, last_accrual) VALUES (?, ?, ?, ?)',
                      (username, ph, 0.0, now))
            conn.commit()
            flash('Registered! Please login.')
            return redirect(url_for('login'))
        except Exception as e:
            flash('Username taken or error')
            return redirect(url_for('register'))
        finally:
            conn.close()
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        conn = get_db()
        c = conn.cursor()
        c.execute('SELECT * FROM users WHERE username = ?', (username,))
        row = c.fetchone()
        if row and bcrypt.verify(password, row['password_hash']):
            session['user_id'] = row['id']
            session['username'] = row['username']
            # apply pending interest on login
            apply_interest_to_user_row(conn, row)
            conn.close()
            return redirect(url_for('dashboard'))
        flash('Invalid credentials')
        conn.close()
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ---- User dashboard ----
@app.route('/dashboard', methods=['GET','POST'])
@login_required
def dashboard():
    uid = session['user_id']
    conn = get_db()
    c = conn.cursor()
    # apply interest on access
    c.execute('SELECT * FROM users WHERE id = ?', (uid,))
    user = c.fetchone()
    apply_interest_to_user_row(conn, user)
    # fetch updated data
    c.execute('SELECT * FROM users WHERE id = ?', (uid,))
    user = c.fetchone()
    # transactions
    c.execute('SELECT * FROM transactions WHERE user_id = ? ORDER BY timestamp DESC LIMIT 200', (uid,))
    txs = c.fetchall()
    conn.close()
    return render_template('dashboard.html', user=user, txs=txs, interval=INTERVAL_SECONDS)

@app.route('/deposit', methods=['POST'])
@login_required
def deposit():
    amount = float(request.form.get('amount', 0))
    if amount <= 0:
        flash('Invalid amount')
        return redirect(url_for('dashboard'))
    uid = session['user_id']
    now = int(time.time())
    conn = get_db()
    c = conn.cursor()
    # apply interest first
    c.execute('SELECT * FROM users WHERE id = ?', (uid,))
    user = c.fetchone()
    apply_interest_to_user_row(conn, user)
    # add deposit
    c.execute('UPDATE users SET balance = balance + ? WHERE id = ?', (amount, uid))
    c.execute('INSERT INTO transactions (user_id, type, amount, timestamp, note) VALUES (?, ?, ?, ?, ?)',
              (uid, 'deposit', amount, now, 'User deposit'))
    conn.commit()
    conn.close()
    flash(f'Deposited {amount}')
    return redirect(url_for('dashboard'))

@app.route('/withdraw', methods=['POST'])
@login_required
def withdraw():
    amount = float(request.form.get('amount', 0))
    if amount <= 0:
        flash('Invalid amount')
        return redirect(url_for('dashboard'))
    uid = session['user_id']
    now = int(time.time())
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE id = ?', (uid,))
    user = c.fetchone()
    apply_interest_to_user_row(conn, user)
    if user['balance'] < amount:
        flash('Insufficient balance')
        conn.close()
        return redirect(url_for('dashboard'))
    c.execute('UPDATE users SET balance = balance - ? WHERE id = ?', (amount, uid))
    c.execute('INSERT INTO transactions (user_id, type, amount, timestamp, note) VALUES (?, ?, ?, ?, ?)',
              (uid, 'withdraw', -amount, now, 'User withdrawal'))
    conn.commit()
    conn.close()
    flash(f'Withdrew {amount}')
    return redirect(url_for('dashboard'))

# ---- Admin ----
@app.route('/admin/login', methods=['GET','POST'])
def admin_login():
    if request.method == 'POST':
        user = request.form['username']
        pw = request.form['password']
        conn = get_db()
        c = conn.cursor()
        c.execute('SELECT * FROM admin WHERE username = ?', (user,))
        row = c.fetchone()
        if row and bcrypt.verify(pw, row['password_hash']):
            session.clear()
            session['admin_id'] = row['id']
            session['admin_user'] = row['username']
            conn.close()
            return redirect(url_for('admin_dashboard'))
        flash('Invalid admin credentials')
        conn.close()
    return render_template('login.html', admin=True)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_id', None)
    session.pop('admin_user', None)
    return redirect(url_for('admin_login'))

@app.route('/admin', methods=['GET','POST'])
@admin_required
def admin_dashboard():
    conn = get_db()
    c = conn.cursor()
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'apply_all':
            total = apply_interest_all()
            flash(f'Applied total interest: {round(total,6)}')
    c.execute('SELECT id, username, balance, last_accrual FROM users ORDER BY id DESC')
    users = c.fetchall()
    c.execute('SELECT t.*, u.username FROM transactions t LEFT JOIN users u ON u.id = t.user_id ORDER BY t.timestamp DESC LIMIT 500')
    txs = c.fetchall()
    conn.close()
    return render_template('admin.html', users=users, txs=txs)

# Optional endpoint for cron to call
@app.route('/cron/apply_interest', methods=['POST'])
def cron_apply_interest():
    # simple token protection (in production use env var)
    token = request.args.get('token')
    if token != 'replace_with_cron_token':
        return jsonify({'error':'unauthorized'}), 401
    total = apply_interest_all()
    return jsonify({'applied_total': total, 'timestamp': int(time.time())})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)