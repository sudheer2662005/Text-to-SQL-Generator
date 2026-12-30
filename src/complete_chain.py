
from dotenv import load_dotenv

# Load Langfuse credentials
load_dotenv()

from langfuse import observe
from langchain_core.runnables import RunnableLambda

from response_chain import response_chain
from redis_cache import get_cached_sql, save_cached_sql
from sql_validator import validate_sql


# Track Gemini SQL generation separately
@observe(
    name="gemini-sql-generation",
    as_type="generation",
    capture_input=False,
    capture_output=False
)
def generate_sql_with_gemini(question, schema):

    return response_chain.invoke({
        "question": question,
        "schema": schema
    })


# Generate SQL with Redis caching and Langfuse monitoring
@observe(
    name="sql-generation-with-redis-cache",
    capture_input=False,
    capture_output=False
)
def generate_sql(data):

    question = data["question"]
    schema = data["schema"]

    # Step 1: Check Redis cache
    cached_sql = get_cached_sql(question, schema)

    if cached_sql:

        print("CACHE HIT: SQL retrieved from Redis.")

        return cached_sql

    print("CACHE MISS: Generating SQL using Gemini.")

    # Step 2: Generate SQL using Gemini
    generated_sql = generate_sql_with_gemini(
        question,
        schema
    )

    # Step 3: Cache only valid SQL queries
    is_valid, message = validate_sql(generated_sql)

    if is_valid:

        saved = save_cached_sql(
            question,
            schema,
            generated_sql
        )

        if saved:
            print("SQL saved in Redis cache.")
        else:
            print("SQL generated, but Redis caching failed.")

    else:

        print("SQL not cached:", message)

    return generated_sql


complete_chain = RunnableLambda(generate_sql)


if __name__ == "__main__":

    from schema_reader import get_database_schema

    question = "Find students who scored above 90 marks."

    schema = get_database_schema("database/students.db")

    print("\nFIRST REQUEST")

    result = complete_chain.invoke({
        "question": question,
        "schema": schema
    })

    print("SQL:", result)

    print("\nSECOND REQUEST")

    result = complete_chain.invoke({
        "question": question,
        "schema": schema
    })

    print("SQL:", result)
