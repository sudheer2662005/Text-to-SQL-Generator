from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from llm_config import llm
from schema_reader import get_database_schema


# Read database structure
schema = get_database_schema("database/students.db")


# CHAIN 1: Understand the user's question

intent_prompt = ChatPromptTemplate.from_template("""
You are a database question understanding assistant.

Understand the user's question and explain what information
they want from the database.

Do not generate SQL.

User question:
{question}
""")

intent_chain = intent_prompt | llm | StrOutputParser()


# CHAIN 2: Identify required database information

schema_prompt = ChatPromptTemplate.from_template("""
You are a database schema analysis assistant.

Identify which table and columns are required
to answer the user's question.

Use only the provided database schema.

Do not generate SQL.

Database schema:
{schema}

User question:
{question}
""")

schema_chain = schema_prompt | llm | StrOutputParser()


# Test both individual chains

if __name__ == "__main__":

    question = "Find students who scored above 90 marks."

    print("USER QUESTION:")
    print(question)

    print("\nQUESTION UNDERSTANDING:")
    intent_result = intent_chain.invoke({
        "question": question
    })
    print(intent_result)

    print("\nSCHEMA ANALYSIS:")
    schema_result = schema_chain.invoke({
        "schema": schema,
        "question": question
    })
    print(schema_result)