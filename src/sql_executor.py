
import sqlite3


def execute_sql(sql_query):

    connection = None

    try:
        # Guardrail 1: Open database in read-only mode
        connection = sqlite3.connect(
            "file:database/students.db?mode=ro",
            uri=True,
            timeout=5
        )

        # Guardrail 2: Prevent database modifications
        connection.execute("PRAGMA query_only = ON")

        # Create cursor
        cursor = connection.cursor()

        # Execute SQL query
        cursor.execute(sql_query)

        # Guardrail 3: Check whether query returns records
        if cursor.description is None:
            return [], "Query did not return any records."

        # Get column names
        columns = [
            description[0]
            for description in cursor.description
        ]

        # Get query results
        rows = cursor.fetchall()

        return columns, rows

    except sqlite3.Error as error:

        return [], f"Database execution error: {error}"

    except Exception as error:

        return [], f"Unexpected error: {error}"

    finally:

        # Always close the database connection
        if connection is not None:
            connection.close()


# Test the SQL executor
if __name__ == "__main__":

    test_queries = [

        "SELECT name, marks FROM students",

        "DELETE FROM students",

        "UPDATE students SET marks = 100",

        "DROP TABLE students"

    ]

    for query in test_queries:

        print("\nSQL QUERY:", query)

        columns, rows = execute_sql(query)

        print("COLUMNS:", columns)
        print("RESULTS:", rows)

        print("-" * 50)
