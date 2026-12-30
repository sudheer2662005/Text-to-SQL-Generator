
from dotenv import load_dotenv
from langfuse import get_client

# Load environment variables from .env
load_dotenv()

# Initialize Langfuse
langfuse = get_client()

# Verify connection
try:
    if langfuse.auth_check():
        print("Langfuse authentication successful!")
        print("Langfuse is connected to your project.")
    else:
        print("Langfuse authentication failed.")

except Exception as error:
    print("Langfuse connection failed.")
    print("Error type:", type(error).__name__)

finally:
    langfuse.shutdown()
