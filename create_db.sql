PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  mobile TEXT UNIQUE,
  dob TEXT,
  aadhaar_path TEXT,
  is_verified INTEGER DEFAULT 0,
  balance REAL DEFAULT 0,
  sms_allowed INTEGER DEFAULT 1
);

CREATE TABLE IF NOT EXISTS otps (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  mobile TEXT,
  otp TEXT,
  created_at TEXT,
  expires_at TEXT
);

CREATE TABLE IF NOT EXISTS tasks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  title TEXT,
  amount REAL,
  assigned_at TEXT,
  status TEXT DEFAULT 'assigned',
  submission_at TEXT,
  submission_text TEXT
);

CREATE TABLE IF NOT EXISTS withdrawals (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  task_id INTEGER,
  amount REAL,
  requested_at TEXT,
  status TEXT DEFAULT 'pending'
);