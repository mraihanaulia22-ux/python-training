from tiktoken import model
import os 
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ask_gemini (
    prompt: str,
    system_instruction: str = "Kamu adalah Assistent bisni yang ringkas dan professional",
    temperature: float = 0.3,
)-> dict:
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=temperature,
                ),
            )
            usage= response.usage_metadata
            return{
                "answer": response.text,
                "input_tokens": usage.prompt_token_count,
                "output_tokens": usage.candidates_token_count,


            }
        except Exception as e:
            wait_time = 2 ** attempt 
            print(f"Percobaan {attempt + 1} gagal ({e}). Coba lagi dalam {wait_time} detik...")
            time.sleep(wait_time)


    raise RuntimeError("Gagal memanggil Gemini API setelah 3 kali percobaan")

if __name__ == "__main__":
    hasil = ask_gemini("Berikan 3 ide nama toko kopi modern yang singkat")
    print("Jawaban:", hasil["answer"])
    print(f"Token -> Input: {hasil['input_tokens']}, Output: {hasil['output_tokens']}")
