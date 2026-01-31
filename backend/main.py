from fastapi import FastAPI
from backend.schemas import ChatRequest, ChatResponse
from backend.llm import generate_response


app = FastAPI()

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    reply = generate_response(request.message)
    return {"reply": reply}
