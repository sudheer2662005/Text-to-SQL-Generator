
import sqlite3

# Connect to our database
connection = sqlite3.connect("database/students.db")

# Create a cursor
cursor = connection.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    department TEXT,
    marks REAL,
    city TEXT
)
""")

# Insert sample student records
students = [
    (1, "Rahul", 21, "CSE", 85.5, "Tirupati"),
    (2, "Priya", 22, "ECE", 91.0, "Chennai"),
    (3, "Arun", 20, "CSE", 78.5, "Bangalore"),
    (4, "Sneha", 21, "IT", 95.0, "Tirupati"),
    (5, "Kiran", 22, "CSE", 88.0, "Hyderabad"),
    (6, "Divya", 20, "ECE", 82.0, "Chennai"),
    (7, "Manoj", 23, "IT", 73.5, "Bangalore"),
    (8, "Anu", 21, "CSE", 97.0, "Tirupati")
]

cursor.executemany("""
INSERT OR IGNORE INTO students
(student_id, name, age, department, marks, city)
VALUES (?, ?, ?, ?, ?, ?)
""", students)

# Save changes
connection.commit()

# Close database connection
connection.close()

print("Student database created successfully!")
