from dotenv import load_dotenv
import os

load_dotenv()
print("API key from .env:", os.getenv("OPENAI_API_KEY"))