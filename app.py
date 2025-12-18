# app.py
from fastapi import FastAPI
from schemas import ChatRequest
from agent import run_agent

app = FastAPI()


@app.post("/chat")
def chat_api(req: ChatRequest):
    answer = run_agent(req.message)
    return {
        "answer": answer
    }
