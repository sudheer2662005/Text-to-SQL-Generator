
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from llm_config import llm


# Single prompt for understanding the question and generating SQL
response_prompt = ChatPromptTemplate.from_template("""
You are an expert SQLite SQL query generator.

Your task is to understand the user's question and generate
the correct SQL query using the database schema.

DATABASE SCHEMA:
{schema}

USER QUESTION:
{question}

RULES:
1. Generate only SELECT queries.
2. Use only the students table.
3. Use only columns present in the database schema.
4. Generate correct SQLite syntax.
5. Do not generate INSERT, UPDATE, DELETE or DROP.
6. Return only the SQL query.
7. Do not include Markdown or explanations.

SQL QUERY:
""")

# One Gemini call
response_chain = response_prompt | llm | StrOutputParser()
