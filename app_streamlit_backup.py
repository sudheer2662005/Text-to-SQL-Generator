import streamlit as st
import sys
from pathlib import Path
import pandas as pd

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent
SRC_DIR = PROJECT_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from main_pipeline import run_pipeline


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Text-to-SQL Generator",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("🤖 AI Text-to-SQL Generator")

st.write(
    "Convert natural language questions into SQL queries "
    "and retrieve results from your database."
)

st.divider()


# ==========================================
# USER INPUT
# ==========================================

question = st.text_area(
    "Enter your question:",
    placeholder="Example: Find students who scored above 90 marks.",
    height=100
)


# ==========================================
# GENERATE SQL
# ==========================================

if st.button("Generate SQL", type="primary"):

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            with st.spinner("AI is processing your question..."):

                response = run_pipeline(question.strip())

            # ======================================
            # HANDLE RESPONSE
            # ======================================

            if isinstance(response, str):

                st.warning(response)

            else:

                # ==================================
                # GENERATED SQL QUERY
                # ==================================

                st.subheader("Generated SQL Query")

                st.code(
                    response.generated_sql,
                    language="sql"
                )

                # ==================================
                # QUERY STATUS
                # ==================================

                st.subheader("Query Status")

                if response.status == "success":

                    st.success(
                        "SQL query executed successfully!"
                    )

                    st.info(response.explanation)

                    # ==================================
                    # DATABASE RESULTS
                    # ==================================

                    st.subheader("Database Results")

                    if response.results:

                        df = pd.DataFrame(response.results)

                        # Add serial number
                        df.insert(
                            0,
                            "S.No",
                            range(1, len(df) + 1)
                        )

                        # Format decimal values
                        for column in df.columns:

                            if pd.api.types.is_float_dtype(df[column]):

                                df[column] = df[column].map(
                                    lambda x: (
                                        f"{x:g}"
                                        if pd.notna(x)
                                        else ""
                                    )
                                )

                        # Left-align headings and values
                        styled_df = (
                            df.style
                            .set_properties(
                                **{"text-align": "left"}
                            )
                            .set_table_styles([
                                {
                                    "selector": "th",
                                    "props": [
                                        ("text-align", "left")
                                    ]
                                }
                            ])
                        )

                        # Display formatted table
                        st.dataframe(
                            styled_df,
                            use_container_width=True,
                            hide_index=True
                        )

                        # Total records
                        st.metric(
                            "Total Records Found",
                            len(response.results)
                        )

                    else:

                        st.info("No matching records found.")

                else:

                    st.error("SQL execution failed.")

                    st.error(response.explanation)

       
        except Exception as error:

            error_message = str(error)

            if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:

                st.error("Gemini API Daily Limit Reached")

                st.warning(
                    "The free-tier API request limit has been reached. "
                    "Please wait for the quota reset or configure another API key."
                )

            else:

                st.error(
                    "Something went wrong while processing your question."
                )

                st.error(error_message)



# ==========================================
# APPLICATION FOOTER
# ==========================================

st.divider()

st.caption(
    "AI Text-to-SQL Generator | Python | LangChain | SQLite | Streamlit"
)
