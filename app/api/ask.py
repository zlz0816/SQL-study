from fastapi import APIRouter
from pydantic import BaseModel
from app.core.nl_to_sql import nl_to_sql

router = APIRouter()

class AskRequest(BaseModel):
    question: str

@router.post("/ask")
def ask_sql(req: AskRequest):
    sql = nl_to_sql(req.question)
    return {
        "success": True,
        "sql": sql
    }