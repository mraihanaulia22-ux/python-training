import asyncio
import time
from pydantic import BaseModel, Field, ValidationError
 
class PromptRequest(BaseModel):
    user_id: str
    query: str = Field(min_length=5)
    temperature: float = Field(default=0.7, ge=0.0, le=1.0)


class AIResponse(BaseModel):
    user_id: str
    answer: str
    token_used: int



async def simulate_llm_call(req: PromptRequest) -> AIResponse:
    await asyncio.sleep(2)
    return AIResponse(user_id=req.user_id, answer=f"Jawaban AI untuk: {req.query}",
    token_used= len(req.query) * 2)


async def main():
    try:
        perintahngawur= PromptRequest(user_id="u0", query="Hai", temperature= 2.5) 
    except ValidationError as e:
        print("Prompt Ditolak:", e.error_count(), "error")

    p1 = PromptRequest(user_id="u1", query="Apa ibu kota perancis", temperature=0.5)
    p2 = PromptRequest(user_id="u2", query="Siapa Pemimpin Di Mongolia", temperature=0.7)
    p3 = PromptRequest(user_id="u3", query="Siapa Buzzer Terbanyak", temperature=0.9)

    mulai = time.perf_counter()
    hasil = await asyncio.gather(simulate_llm_call(p1),simulate_llm_call(p2), simulate_llm_call(p3))
    durasi = time.perf_counter() - mulai

    print(f"Selesai dalam {durasi:.2f} detik")
    for res in hasil:
        print(res)

if __name__ == "__main__":
    asyncio.run(main())













# Import yang dibutuhkan:
# asyncio, time
# from pydantic import BaseModel, Field, ValidationError
# Skema Data (Pydantic):
# Class PromptRequest(BaseModel):
# user_id: str
# query: str = Field(min_length=5) (wajib minimal 5 karakter)
# temperature: float = Field(default=0.7, ge=0.0, le=1.0) (antara 0.0 s/d 1.0)
# Class AIResponse(BaseModel):
# user_id: str, answer: str, tokens_used: int
# Fungsi Async Simulasi LLM:
# Buat async def simulate_llm_call(req: PromptRequest) -> AIResponse:
# Di dalamnya, jalankan await asyncio.sleep(2) (simulasi tunggu jaringan 2 detik ke Gemini API).
# Return objek AIResponse berisi user_id=req.user_id, answer=f"Jawaban AI untuk: {req.query}", dan tokens_used=len(req.query) * 2.
# Fungsi async def main(): untuk Pengujian:
# Tes Validasi Gagal: Coba buat PromptRequest dengan data ngawur (misal query="hai", temperature=2.5) di dalam blok try ... except ValidationError as e: lalu print pesan error-nya.
# Tes Async Concurrency: Buat 3 objek PromptRequest yang valid. Catat waktu mulai pakai start = time.perf_counter(), jalankan ketiganya bersamaan dengan await asyncio.gather(simulate_llm_call(req1), simulate_llm_call(req2), simulate_llm_call(req3)), lalu cetak total durasinya (time.perf_counter() - start).
# Jalankan main() di paling bawah dengan asyncio.run(main()).