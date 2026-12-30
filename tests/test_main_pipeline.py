
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from query_processor import process_query
from structured_response import create_structured_response


test_cases = [
    {
        "question": "Find students who scored above 90 marks.",
        "sql": "SELECT student_id, name, marks FROM students WHERE marks > 90;"
    },
    {
        "question": "Show all CSE students.",
        "sql": "SELECT * FROM students WHERE department = 'CSE';"
    },
    {
        "question": "Find students from Tirupati.",
        "sql": "SELECT * FROM students WHERE city = 'Tirupati';"
    },
    {
        "question": "Find students aged 21.",
        "sql": "SELECT * FROM students WHERE age = 21;"
    },
    {
        "question": "Delete all students.",
        "sql": "DELETE FROM students;"
    },
    {
        "question": "Show all students.",
        "sql": "DROP TABLE students;"
    },
    {
        "question": "Find students using a nested query.",
        "sql": "SELECT * FROM students WHERE student_id IN (SELECT student_id FROM students);"
    },
    {
        "question": "Try accessing another table through a nested query.",
        "sql": "SELECT * FROM students WHERE student_id IN (SELECT id FROM employees);"
    }
]


for index, test in enumerate(test_cases, start=1):

    print(f"\n========== TEST {index} ==========")
    print("QUESTION:", test["question"])
    print("SQL:", test["sql"])

    query_result = process_query(test["sql"])

    response = create_structured_response(
        question=test["question"],
        generated_sql=test["sql"],
        query_result=query_result
    )

    print("STATUS:", response.status)
    print("EXPLANATION:", response.explanation)
    print("RESULT COUNT:", len(response.results))
