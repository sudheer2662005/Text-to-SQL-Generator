
import re

from langchain_core.runnables import RunnableBranch, RunnableLambda


# Database-specific words from the students table
DATABASE_KEYWORDS = {
    "student",
    "students",
    "marks",
    "department",
    "city",
    "age",
    "name",
    "student_id"
}


def is_database_question(data):

    question = data.get("question", "")

    # Guardrail 1: Check input type
    if not isinstance(question, str):
        return False

    # Guardrail 2: Reject empty questions
    if not question.strip():
        return False

    # Guardrail 3: Limit question length
    if len(question) > 1000:
        return False

    # Guardrail 4: Match complete words only
    words = set(re.findall(r"\b[a-zA-Z_]+\b", question.lower()))

    # Check for database-related words
    return bool(words.intersection(DATABASE_KEYWORDS))


def generate_sql(data):

    return "Valid database question. SQL generation route selected."


def reject_question(data):

    return (
        "This question does not appear to be related "
        "to the students database. Please ask a question "
        "about students."
    )


router = RunnableBranch(
    (
        RunnableLambda(is_database_question),
        RunnableLambda(generate_sql)
    ),
    RunnableLambda(reject_question)
)


if __name__ == "__main__":

    questions = [
        "Find students who scored above 90 marks.",
        "Show all CSE students.",
        "Find the average marks of students.",
        "Tell me a joke.",
        "Find a joke about animals.",
        "What is the weather today?",
        "",
        "Show me the student details."
    ]

    for question in questions:

        print("\nUSER QUESTION:")
        print(question)

        result = router.invoke({"question": question})

        print("\nROUTER RESPONSE:")
        print(result)

        print("-" * 50)
