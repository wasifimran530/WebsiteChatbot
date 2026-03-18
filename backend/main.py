from fastapi import FastAPI
from pydantic import BaseModel
from rag_service import ask_question
app = FastAPI()

class QuestionRequest(BaseModel):
    question: str

@app.post("/chat")
def chat(req: QuestionRequest):

    answer = ask_question(req.question)

    return {
        "question": req.question,
        "answer": answer
    }