"""API: Intelligence Query Routes"""
from fastapi import APIRouter
from pydantic import BaseModel
from backend.layer16_rag.query_engine import query_intelligence

router = APIRouter()

class QueryRequest(BaseModel):
    question: str
    language: str = "en"

@router.post("/")
async def query(req: QueryRequest):
    result = await query_intelligence(req.question)
    return result

@router.get("/suggest")
async def get_suggestions():
    return {"suggestions": [
        "What is India's energy exposure to Iran conflict?",
        "How does Red Sea crisis affect India?",
        "Which Indian schemes are at risk from semiconductor shortage?",
        "What is India's oil import vulnerability?",
        "Analyze Pakistan stability for India",
        "What is India's resilience score today?",
    ]}
