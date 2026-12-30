
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Load .env from the project folder
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("ERROR: API key not found.")
    print("Check your .env file and GROQ_API_KEY variable.")

else:
    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": "Say hello briefly."
                }
            ]
        )

        print("SUCCESS! Groq AI is connected.")
        print(response.choices[0].message.content)

    except Exception as error:
        print("Groq connection failed.")
        print("Error:", error)
