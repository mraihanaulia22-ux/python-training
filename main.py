import asyncio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from ai_validator import PromptRequest, AIResponse

app = FastAPI(title="AI Assistent Service")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/chat", response_model=AIResponse)
async def chat(req: PromptRequest):
    await asyncio.sleep(1)
    return AIResponse(user_id=req.user_id, answer=f"Jawaban AI untuk: {req.query}", token_used=len(req.query) * 2)

@app.post("/chat/stream")
async def stream(req: PromptRequest):
    async def event_generator():
        katas = f"Request {req.query} sedang dikerjakan".split()
        for kata in katas:
            yield f"data: {kata}\n\n"
            await asyncio.sleep(0.2)

    return StreamingResponse(event_generator(), media_type="text/event-stream") 

