import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not found in environment variables.")
        print("Please set it in your .env file.")
        return

    client = genai.Client(api_key=api_key)
    model_id = "gemini-2.0-flash"

    print(f"--- Initializing Agent with model: {model_id} ---")

    # Simple chat example
    response = client.models.generate_content(
        model=model_id,
        contents="Hello! You are an AI agent built with the Google Gen AI SDK. Introduce yourself briefly."
    )

    print("\nAgent Response:")
    print(response.text)

if __name__ == "__main__":
    main()
