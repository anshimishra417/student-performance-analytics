import sqlite3

conn = sqlite3.connect("students.db")
c = conn.cursor()

# Drop old tables
c.execute("DROP TABLE IF EXISTS users")
c.execute("DROP TABLE IF EXISTS students")
c.execute("DROP TABLE IF EXISTS feedback")

# Users table
c.execute('''
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
''')

# Students table
c.execute('''
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    subject1 INTEGER,
    subject2 INTEGER,
    subject3 INTEGER,
    study_hours REAL,
    final_grade TEXT,
    strong_subject TEXT,
    weak_subject TEXT,
    performance TEXT,
    suggestion TEXT,
    future_prediction TEXT
)
''')

# Feedback table
c.execute('''
CREATE TABLE feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    feedback_text TEXT,
    sentiment TEXT
)
''')

conn.commit()
conn.close()
print("✅ Database setup complete with users, students, and feedback tables.")
