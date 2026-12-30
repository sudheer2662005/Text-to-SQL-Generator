
from dotenv import load_dotenv

# Load environment variables before initializing Langfuse
load_dotenv()

from langfuse import observe

from conditional_router import router
from query_processor import process_query
from structured_response import create_structured_response


# Step 1: Monitor conditional routing
@observe(
    name="conditional-routing",
    capture_input=False,
    capture_output=False
)
def check_question(question):

    return router.invoke({
        "question": question
    })


# Step 2: Monitor SQL validation and execution
@observe(
    name="sql-validation-and-execution",
    capture_input=False,
    capture_output=False
)
def validate_and_execute(generated_sql):

    return process_query(generated_sql)


# Step 3: Monitor final response generation
@observe(
    name="structured-response-generation",
    capture_input=False,
    capture_output=False
)
def generate_final_response(question, generated_sql, query_result):

    return create_structured_response(
        question=question,
        generated_sql=generated_sql,
        query_result=query_result
    )


# Main pipeline trace
@observe(
    name="text-to-sql-pipeline",
    capture_input=False,
    capture_output=False
)
def run_pipeline(question):

    # Step 1: Check the question using conditional routing
    route_result = check_question(question)

    # Step 2: Reject unrelated questions
    if not isinstance(route_result, str) or not route_result.startswith("SELECT"):

        if isinstance(route_result, str) and route_result.startswith("This question"):
            return route_result

    # Step 3: Generate SQL through the existing complete chain
    from complete_chain import complete_chain
    from schema_reader import get_database_schema

    schema = get_database_schema("database/students.db")

    generated_sql = complete_chain.invoke({
        "question": question,
        "schema": schema
    })

    # Step 4: Validate and execute SQL
    query_result = validate_and_execute(generated_sql)

    # Step 5: Create structured response
    final_response = generate_final_response(
        question=question,
        generated_sql=generated_sql,
        query_result=query_result
    )

    return final_response


if __name__ == "__main__":

    question = "Find students who scored above 90 marks."

    print("USER QUESTION:")
    print(question)

    result = run_pipeline(question)

    if hasattr(result, "model_dump_json"):

        print("\nFINAL STRUCTURED RESPONSE:")
        print(result.model_dump_json(indent=4))

    else:

        print("\nFINAL RESPONSE:")
        print(result)

    # Flush pending Langfuse events
    from langfuse import get_client

    langfuse = get_client()
    langfuse.flush()
    langfuse.shutdown()
