import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

def get_bot_reply(user_message: str) -> str:
    response = client.models.generate_content(
        model='gemini-2.5-flash-lite',
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction="Answer in simple words, 1–2 lines"
        )
    )
    return response.text
