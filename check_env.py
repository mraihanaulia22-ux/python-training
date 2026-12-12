import os
from dotenv import load_dotenv

load_dotenv()

secret = os.getenv("GEMINI_API_KEY")

if secret:
    print(f"Secret Loaded. Length: {len(secret)}")
else:
    print("Error: GEMINI_API_KEY not found in .env")