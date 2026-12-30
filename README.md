# Text-to-SQL Generator

An AI-powered application that converts natural-language questions into SQL queries and executes them against a SQLite database. Users can ask questions in plain English and view the generated SQL and query results.

## Features

- **Natural Language to SQL:** Converts user questions into SQL using Google Gemini.
- **SQL Validation:** Uses SQLGlot to validate generated SQL and restrict access to permitted tables and columns.
- **Read-Only Execution:** Executes queries against SQLite in read-only mode.
- **Redis Caching:** Caches validated SQL queries to reduce repeated LLM requests and response time.
- **Langfuse Observability:** Tracks pipeline execution and monitors LLM operations.
- **LLM Evaluation:** Evaluates SQL validity, execution success, and result accuracy using a test dataset.
- **Guardrails:** Includes input checks, question routing, SQL validation, and database-level read-only protection.
- **Gradio Interface:** Provides a simple interactive web application.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| SQL Database | SQLite |
| SQL Validation | SQLGlot |
| Caching | Redis / Memurai |
| Observability | Langfuse |
| User Interface | Gradio |
| Data Processing | Pandas |

## Project Architecture

1. User enters a natural-language question.
2. The conditional router checks whether the question relates to the student database.
3. The system retrieves the database schema.
4. Redis checks whether a previously validated SQL query is cached.
5. If there is a cache miss, Google Gemini generates the SQL query.
6. SQLGlot validates the generated query against the configured restrictions.
7. The validated query executes against the read-only SQLite database.
8. The application displays the SQL query and results.
9. Langfuse monitors pipeline execution and evaluation scores.

## Project Structure

```text
Text-to-SQL-Generator/
├── app.py
├── database/
│   ├── create_database.py
│   ├── students.db
│   └── view_database.py
├── src/
│   ├── main_pipeline.py
│   ├── complete_chain.py
│   ├── conditional_router.py
│   ├── query_processor.py
│   ├── redis_cache.py
│   ├── schema_reader.py
│   ├── sql_generator.py
│   ├── sql_validator.py
│   ├── sql_executor.py
│   ├── evaluation.py
│   ├── evaluation_langfuse.py
│   ├── langfuse_config.py
│   └── ...
├── tests/
│   ├── evaluation_dataset.py
│   └── test_main_pipeline.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Text-to-SQL-Generator.git
cd Text-to-SQL-Generator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_BASE_URL=https://cloud.langfuse.com
```

Never commit your `.env` file or expose API keys.

### 5. Start Redis

Start your local Redis-compatible service, such as Memurai on Windows.

### 6. Run the application

```bash
python app.py
```

Open the local Gradio interface at:

`http://127.0.0.1:7860`

## Evaluation

Run the evaluation suite:

```bash
python .\src\evaluation.py
```

Run evaluation with Langfuse tracking:

```bash
python .\src\evaluation_langfuse.py
```

### Current Evaluation Results

The initial evaluation dataset contains eight test cases.

| Metric | Result |
|---|---:|
| SQL Validity | 100% |
| Execution Success | 100% |
| Result Accuracy | 100% |

These results reflect the current eight test cases and sample database; they do not establish performance on all possible questions.

Evaluation scores are also sent to Langfuse for monitoring.

## Guardrails

- Rejects empty or excessively long inputs.
- Routes questions based on student database keywords.
- Allows only SELECT statements.
- Restricts table and column access.
- Rejects multiple SQL statements and SQL comments.
- Executes database queries in read-only mode.

## Future Improvements

- Improve semantic question classification.
- Expand the evaluation dataset.
- Support additional database schemas.
- Improve query-generation accuracy.
- Deploy the application to a cloud platform with hosted Redis.

## Author

**S. Sudheer**

- GitHub: https://github.com/sudheer2662005
- LinkedIn: https://www.linkedin.com/in/sudheer001