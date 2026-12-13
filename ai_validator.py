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









   



