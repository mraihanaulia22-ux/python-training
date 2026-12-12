import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
elif api_key == "your_api_key_here":
    print("Please Write Your API Key Here")
else:
    print(f"Secret Loaded. Length: {len(api_key)}")



