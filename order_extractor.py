import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


class OrderItem(BaseModel):
    nama_produk: str
    qty: int

class OrderExtraction(BaseModel):
    items: list[OrderItem]
    alamat: str
    metode_bayar: str

def extract_order(chat_text: str) -> OrderExtraction:
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents= f"Ekstrak data pesanan dari chat berikut:\n{chat_text}",
        config=types.GenerateContentConfig(
            temperature=0.0,
            response_mime_type="application/json",
            response_schema=OrderExtraction,
        ),
    )

    return OrderExtraction.model_validate_json(response.text)


if __name__ == "__main__":
    chat_wa = "Halo kak, saya mau pesan es kopi susu gula aren 2 dan croissant coklat 1 yaa. Kirim ke JL. Uniska No 14 Banjarbaru. Untuk pembayaran menggunakan QRIS"
    hasil = extract_order(chat_wa)
    print("Alamat:", hasil.alamat)
    print("Metode Pembayaran:", hasil.metode_bayar)
    print("Daftar Item:")
    for item in hasil.items:
        print(f" - {item.nama_produk} x {item.qty}")
