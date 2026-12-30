from sql_validator import validate_sql
from sql_executor import execute_sql


def process_query(sql_query):

    # Step 1: Validate SQL query
    is_valid, message = validate_sql(sql_query)

    if not is_valid:
        return {
            "success": False,
            "message": message,
            "columns": [],
            "results": []
        }

    # Step 2: Execute valid SQL query
    columns, rows = execute_sql(sql_query)

    # Step 3: Check execution result
    if isinstance(rows, str):
        return {
            "success": False,
            "message": rows,
            "columns": [],
            "results": []
        }

    return {
        "success": True,
        "message": "Query executed successfully.",
        "columns": columns,
        "results": rows
    }


# Test the query processor
if __name__ == "__main__":

    test_queries = [
        "SELECT * FROM students",
        "DELETE FROM students",
        "SELECT name, marks FROM students"
    ]

    for query in test_queries:

        print("\nSQL QUERY:", query)

        response = process_query(query)

        print("SUCCESS:", response["success"])
        print("MESSAGE:", response["message"])
        print("COLUMNS:", response["columns"])
        print("RESULTS:", response["results"])