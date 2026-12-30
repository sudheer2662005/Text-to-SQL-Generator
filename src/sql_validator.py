
import sqlglot
from sqlglot import exp


ALLOWED_TABLES = {"students"}

ALLOWED_COLUMNS = {
    "student_id",
    "name",
    "age",
    "department",
    "marks",
    "city"
}


def validate_sql(sql_query):

    try:
        # Guardrail 1: Check empty input
        if not isinstance(sql_query, str) or not sql_query.strip():
            return False, "SQL query cannot be empty."

        # Guardrail 2: Limit query length
        if len(sql_query) > 5000:
            return False, "SQL query is too long."

        # Guardrail 3: Reject SQL comments
        if "--" in sql_query or "/*" in sql_query or "*/" in sql_query:
            return False, "SQL comments are not allowed."

        # Guardrail 4: Parse SQL using SQLite syntax
        parsed_queries = sqlglot.parse(
            sql_query,
            read="sqlite"
        )

        # Guardrail 5: Allow only one statement
        if len(parsed_queries) != 1 or parsed_queries[0] is None:
            return False, "Only one SQL statement is allowed."

        query = parsed_queries[0]

        # Guardrail 6: Allow only SELECT
        if not isinstance(query, exp.Select):
            return False, "Only SELECT queries are allowed."

        # Guardrail 7: Check all table references
        tables = list(query.find_all(exp.Table))

        if not tables:
            return False, "Query must access the students table."

        for table in tables:

            table_name = table.name.lower()

            if table_name not in ALLOWED_TABLES:
                return False, (
                    f"Access to table '{table_name}' is not allowed."
                )

            if table.db or table.catalog:
                return False, "Qualified table references are not allowed."

        # Guardrail 8: Check all column references
        for column in query.find_all(exp.Column):

            column_name = column.name.lower()

            if column_name == "*":
                continue

            if column_name not in ALLOWED_COLUMNS:
                return False, (
                    f"Column '{column_name}' is not allowed."
                )

        # Guardrail 9: Block SELECT INTO
        if query.args.get("into") is not None:
            return False, "SELECT INTO operations are not allowed."

        return True, "SQL query is valid."

    except Exception:
        return False, "Invalid SQL query."


if __name__ == "__main__":

    test_queries = [

        # Valid queries
        "SELECT * FROM students",
        "SELECT name, marks FROM students",
        "SELECT AVG(marks) FROM students",

        # Invalid tables and columns
        "SELECT * FROM employees",
        "SELECT password FROM students",

        # Unsafe operations
        "DELETE FROM students",
        "DROP TABLE students",
        "UPDATE students SET marks = 100",
        "INSERT INTO students VALUES (10, 'Test', 20, 'CSE', 90, 'Tirupati')",

        # Multiple statements
        "SELECT * FROM students; DELETE FROM students",

        # Nested unauthorized table
        "SELECT * FROM students WHERE student_id IN (SELECT id FROM employees)",

        # Invalid input
        "",
        "SELECT * FROM students -- comment"
    ]

    for sql in test_queries:

        is_valid, message = validate_sql(sql)

        print("\nSQL:", sql)
        print("Valid:", is_valid)
        print("Message:", message)

        print("-" * 50)
