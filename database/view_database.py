
import sqlite3

# Connect to the existing database
connection = sqlite3.connect("database/students.db")

# Create cursor
cursor = connection.cursor()

# Read all student records
cursor.execute("SELECT * FROM students")

# Get all records
records = cursor.fetchall()

# Display records
print("STUDENT DATABASE")
print("-" * 60)

for record in records:
    print(record)

# Close connection
connection.close()
