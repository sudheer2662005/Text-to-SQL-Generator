
from response_schema import SQLResponse


def create_structured_response(
    question,
    generated_sql,
    query_result
):

    if query_result["success"]:

        columns = query_result["columns"]
        rows = query_result["results"]

        results = [
            dict(zip(columns, row))
            for row in rows
        ]

        status = "success"

        explanation = (
            f"Query executed successfully. "
            f"Found {len(results)} records."
        )

    else:

        columns = []
        results = []
        status = "failed"
        explanation = query_result["message"]

    response = SQLResponse(
        question=question,
        generated_sql=generated_sql,
        status=status,
        columns=columns,
        results=results,
        explanation=explanation
    )

    return response


if __name__ == "__main__":

    sample_result = {
        "success": True,
        "columns": ["student_id", "name", "marks"],
        "results": [
            (2, "Priya", 91.0),
            (4, "Sneha", 95.0),
            (8, "Anu", 97.0)
        ]
    }

    final_response = create_structured_response(
        question="Find students who scored above 90 marks.",
        generated_sql="SELECT student_id, name, marks FROM students WHERE marks > 90;",
        query_result=sample_result
    )

    print(final_response.model_dump_json(indent=4))
