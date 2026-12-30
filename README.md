# 🤖 AI Text-to-SQL Generator

An AI-powered application that converts natural-language questions into SQL queries and executes them against a SQLite database. Users can ask questions in plain English and view generated SQL queries, explanations, and database results.

**Live Demo:** https://text-to-sql-generator-rmcu.onrender.com

**GitHub Repository:** https://github.com/sudheer2662005/Text-to-SQL-Generator

## 🚀 Features

- **Natural Language to SQL:** Converts plain-English questions into SQL using Google Gemini.
- **SQL Validation:** Uses SQLGlot to validate generated SQL queries.
- **Read-Only Execution:** Executes queries against SQLite in read-only mode.
- **Redis Caching:** Caches validated SQL queries to reduce repeated LLM requests.
- **Cloud Redis Support:** Supports hosted Redis through Upstash using `REDIS_URL`.
- **Langfuse Observability:** Tracks pipeline execution and LLM operations.
- **LLM Evaluation:** Evaluates SQL validity, execution success, and result accuracy.
- **Guardrails:** Includes input validation, question routing, SQL restrictions, and database-level protection.
- **Gradio Interface:** Provides an interactive web application.
- **Cloud Deployment:** Deployed using Render.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| Database | SQLite |
| SQL Validation | SQLGlot |
| Caching | Redis / Memurai / Upstash |
| Observability | Langfuse |
| User Interface | Gradio |
| Data Processing | Pandas |
| Deployment | Render |

## 🏗️ Project Architecture

1. User enters a natural-language question.
2. The conditional router checks whether the question relates to the student database.
3. The system retrieves the database schema.
4. Redis checks whether a previously validated SQL query is cached.
5. If there is a cache miss, Google Gemini generates the SQL query.
6. SQLGlot validates the generated query against configured restrictions.
7. The validated query executes against the read-only SQLite database.
8. The application displays the SQL query, explanation, and database results.
9. Langfuse monitors pipeline execution and evaluation scores.

## 📁 Project Structure

```text
Text-to-SQL-Generator/
│
├── app.py
├── app_streamlit_backup.py
│
├── database/
│   ├── create_database.py
│   ├── students.db
│   └── view_database.py
│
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
│
├── tests/
│   ├── evaluation_dataset.py
│   └── test_main_pipeline.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sudheer2662005/Text-to-SQL-Generator.git
cd Text-to-SQL-Generator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows PowerShell:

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

For hosted Redis, configure:

```env
REDIS_URL=your_upstash_redis_connection_url
```

For local development, start Memurai or another Redis-compatible service. If `REDIS_URL` is not configured, the application uses local Redis at `localhost:6379`.

**Security:** Never commit `.env` files, passwords, or API keys to GitHub.

### 5. Run the application

```bash
python app.py
```

Open the local Gradio interface:

```text
http://127.0.0.1:7860
```

## 📊 Evaluation

Run the evaluation suite:

```powershell
python .\src\evaluation.py
```

Run evaluation with Langfuse tracking:

```powershell
python .\src\evaluation_langfuse.py
```

### Current Evaluation Results

The initial evaluation dataset contains eight test cases.

| Metric | Result |
|---|---:|
| SQL Validity | 100% |
| Execution Success | 100% |
| Result Accuracy | 100% |

All eight test cases passed in the current evaluation.

*These results apply only to the current eight test cases and sample database. They do not establish accuracy for all possible natural-language questions.*

## 🔐 Guardrails and Security

- Rejects empty or excessively long inputs.
- Routes questions based on student database keywords.
- Allows only SELECT statements.
- Restricts table and column access.
- Rejects multiple SQL statements and SQL comments.
- Executes queries in read-only database mode.
- Uses Redis caching only for validated SQL queries.

## ☁️ Deployment

The application is deployed on Render.

**Live Application:** https://text-to-sql-generator-rmcu.onrender.com

Hosted Redis configuration is supported through the `REDIS_URL` environment variable. Redis credentials and Gemini/Langfuse API keys are configured as deployment environment variables rather than committed to the repository.

## 🔮 Future Improvements

- Improve semantic question classification.
- Expand the evaluation dataset.
- Support additional database schemas.
- Improve query-generation accuracy.
- Add more comprehensive security and performance tests.

## 👨‍💻 Author

**S. Sudheer**

- GitHub: https://github.com/sudheer2662005
- LinkedIn: https://www.linkedin.com/in/sudheer001

---

*Built with Python, Google Gemini, LangChain, SQLite, Redis, Langfuse and Gradio.*
