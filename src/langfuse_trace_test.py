
from dotenv import load_dotenv

# Load credentials from the project's .env file
load_dotenv()

from langfuse import observe, get_client


@observe(name="langfuse-connection-test")
def create_test_trace():

    print("Creating Langfuse test trace...")

    return {
        "status": "success",
        "message": "Text-to-SQL Langfuse integration test"
    }


if __name__ == "__main__":

    langfuse = get_client()

    # Verify authentication before creating a trace
    if not langfuse.auth_check():
        print("Langfuse authentication failed.")
    else:
        result = create_test_trace()

        print("Test result:", result)

        langfuse.flush()

        print("Trace flushed to Langfuse.")

    langfuse.shutdown()
