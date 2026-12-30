
import sqlite3

def get_database_schema(database_path):
    # Connect to database
    connection = sqlite3.connect(database_path)

    # Create cursor
    cursor = connection.cursor()

    # Get all table names
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()

    schema = ""

    # Read each table
    for table in tables:
        table_name = table[0]

        schema += f"\nTable: {table_name}\n"

        # Get column information
        cursor.execute(f"PRAGMA table_info({table_name})")

        columns = cursor.fetchall()

        for column in columns:
            column_name = column[1]
            column_type = column[2]

            schema += f"- {column_name}: {column_type}\n"

    connection.close()

    return schema


# Test the function
if __name__ == "__main__":
    database_path = "database/students.db"

    result = get_database_schema(database_path)

    print("DATABASE SCHEMA")
    print("-------------------------")
    print(result)
