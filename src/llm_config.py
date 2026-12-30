import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key from .env file
load_dotenv()

# Read Google API key
api_key = os.getenv("GOOGLE_API_KEY")

# Check whether API key exists
if not api_key:
    raise ValueError("Google API key not found. Check your .env file.")

# Connect to Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-helium",
    temperature=0
)

# Test Gemini connection
if __name__ == "__main__":

    response = llm.invoke(
        "Hello Gemini! Reply with: Text-to-SQL project connection successful."
    )

    print("GEMINI RESPONSE:")
    print(response.content)