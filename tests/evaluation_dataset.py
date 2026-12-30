
# Evaluation dataset for Text-to-SQL Generator

EVALUATION_DATASET = [

    {
        "id": 1,
        "question": "Show all students.",
        "expected_sql": "SELECT * FROM students"
    },

    {
        "id": 2,
        "question": "Find students who scored above 90 marks.",
        "expected_sql": "SELECT * FROM students WHERE marks > 90"
    },

    {
        "id": 3,
        "question": "Show all CSE students.",
        "expected_sql": "SELECT * FROM students WHERE department = 'CSE'"
    },

    {
        "id": 4,
        "question": "Find students from Tirupati.",
        "expected_sql": "SELECT * FROM students WHERE city = 'Tirupati'"
    },

    {
        "id": 5,
        "question": "Show students older than 21.",
        "expected_sql": "SELECT * FROM students WHERE age > 21"
    },

    {
        "id": 6,
        "question": "Find the average marks of all students.",
        "expected_sql": "SELECT AVG(marks) FROM students"
    },

    {
        "id": 7,
        "question": "Show students who scored below 60 marks.",
        "expected_sql": "SELECT * FROM students WHERE marks < 60"
    },

    {
        "id": 8,
        "question": "Count the total number of students.",
        "expected_sql": "SELECT COUNT(*) FROM students"
    }
]
