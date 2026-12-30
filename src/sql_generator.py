from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from llm_config import llm
from schema_reader import get_database_schema


# Read the database structure
schema = get_database_schema("database/students.db")


# Create instructions for Gemini
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert SQL query generator.

        Your task is to convert English questions into SQLite SQL queries.

        Follow these rules:
        1. Generate only SELECT queries.
        2. Use only tables and columns from the given database schema.
        3. Never generate INSERT, UPDATE, DELETE or DROP queries.
        4. Return only SQL code.
        5. Do not include explanations or Markdown code blocks.

        Database schema:
        {schema}
        """
    ),
    (
        "human",
        "Convert this question into SQL: {question}"
    )
])


# Convert Gemini response into plain text
output_parser = StrOutputParser()


# Connect prompt, Gemini and output parser
sql_chain = prompt | llm | output_parser


# Function to generate SQL
def generate_sql(question):

    response = sql_chain.invoke({
        "schema": schema,
        "question": question
    })

    return response.strip()


# Test the SQL generator
if __name__ == "__main__":

    question = "Show all students from CSE department"

    sql_query = generate_sql(question)

    print("USER QUESTION:")
    print(question)

    print("\nGENERATED SQL:")
    print(sql_query)