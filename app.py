
import os
import time
import sys
from pathlib import Path

import gradio as gr
import pandas as pd


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent
SRC_DIR = PROJECT_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from main_pipeline import run_pipeline


# --------------------------------------------------
# SQL GENERATION FUNCTION
# --------------------------------------------------

def generate_sql(question):

    start_time = time.time()

    print("\n--- NEW REQUEST ---", flush=True)

    # Guardrail 1: Empty question
    if not question or not question.strip():

        return (
            "",
            "Please enter a question.",
            pd.DataFrame(),
            ""
        )

    question = question.strip()

    # Guardrail 2: Maximum question length
    if len(question) > 1000:

        return (
            "",
            "Question is too long.",
            pd.DataFrame(),
            "Please enter a question with fewer than 1000 characters."
        )

    try:

        print("Starting pipeline...", flush=True)

        response = run_pipeline(question)

        print(
            "Pipeline completed in:",
            round(time.time() - start_time, 2),
            "seconds",
            flush=True
        )

        # Handle rejected questions
        if isinstance(response, str):

            return (
                "",
                "Question rejected.",
                pd.DataFrame(),
                response
            )

        # Extract structured response
        generated_sql = response.generated_sql
        status = response.status
        explanation = response.explanation
        results = response.results

        # Convert database results into DataFrame
        if results:

            df = pd.DataFrame(results)

            df.insert(
                0,
                "S.No",
                range(1, len(df) + 1)
            )

        else:

            df = pd.DataFrame()

        # Query execution status
        if status == "success":

            status_message = "SQL query executed successfully!"

        else:

            status_message = "SQL execution failed."

        print(
            "Total Gradio function time:",
            round(time.time() - start_time, 2),
            "seconds",
            flush=True
        )

        return (
            generated_sql,
            status_message,
            df,
            explanation
        )

    except Exception as error:

        # Keep technical details in server logs
        print(
            "ERROR:",
            type(error).__name__,
            flush=True
        )

        error_message = str(error)

        if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:

            return (
                "",
                "Gemini API quota reached.",
                pd.DataFrame(),
                "Please wait for the API quota to reset."
            )

        return (
            "",
            "Something went wrong.",
            pd.DataFrame(),
            "Please try again later."
        )


# --------------------------------------------------
# GRADIO USER INTERFACE
# --------------------------------------------------

with gr.Blocks(
    title="AI Text-to-SQL Generator",
    theme=gr.themes.Soft()
) as demo:

    gr.Markdown(
        """
        # 🤖 AI Text-to-SQL Generator

        Convert natural language questions into SQL queries
        and retrieve results from your students database.

        **Powered by Gemini AI, LangChain, SQLite and Redis**
        """
    )

    question_input = gr.Textbox(
        label="Enter your question",
        placeholder="Example: Find students who scored above 90 marks.",
        lines=3,
        max_lines=5
    )

    generate_button = gr.Button(
        "Generate SQL",
        variant="primary"
    )

    gr.Markdown("## Generated SQL Query")

    sql_output = gr.Code(
        label="SQL Query",
        language="sql",
        interactive=False
    )

    gr.Markdown("## Query Status")

    status_output = gr.Textbox(
        label="Execution Status",
        interactive=False
    )

    explanation_output = gr.Textbox(
        label="Explanation",
        interactive=False,
        lines=3
    )

    gr.Markdown("## Database Results")

    results_output = gr.Dataframe(
        label="Student Records",
        interactive=False
    )

    outputs = [
        sql_output,
        status_output,
        results_output,
        explanation_output
    ]

    # Generate SQL button
    generate_button.click(
        fn=generate_sql,
        inputs=question_input,
        outputs=outputs
    )

    # Press Enter to generate SQL
    question_input.submit(
        fn=generate_sql,
        inputs=question_input,
        outputs=outputs
    )

    # Example questions
    gr.Examples(
        examples=[
            ["Find students who scored above 90 marks."],
            ["Show all CSE students."],
            ["Find students from Tirupati."],
            ["Find students whose age is 21."]
        ],
        inputs=question_input
    )

    gr.Markdown(
        """
        ---
        **AI Text-to-SQL Generator**

        Python | LangChain | Gemini AI | SQLite | Redis | Langfuse | Gradio
        """
    )


# --------------------------------------------------
# APPLICATION ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    demo.queue()

    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
