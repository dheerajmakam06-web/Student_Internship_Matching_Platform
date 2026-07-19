import sqlite3

conn = sqlite3.connect("database/student_internship.db")
cursor = conn.cursor()

# Students Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
fullname TEXT,
email TEXT UNIQUE,
password TEXT,
college TEXT,
branch TEXT,
cgpa REAL,
skills TEXT
)
""")

# Companies Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS companies(
id INTEGER PRIMARY KEY AUTOINCREMENT,
company_name TEXT,
hr_name TEXT,
email TEXT UNIQUE,
password TEXT,
location TEXT
)
""")

# Internship Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS internships(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
company TEXT,
location TEXT,
duration TEXT,
stipend INTEGER,
skills TEXT
)
""")

# Applications Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS applications(
id INTEGER PRIMARY KEY AUTOINCREMENT,
student_name TEXT,
student_email TEXT,
internship_title TEXT,
company_name TEXT,
status TEXT DEFAULT 'Pending'
)
""")

conn.commit()
conn.close()

print("Database Created Successfully!")