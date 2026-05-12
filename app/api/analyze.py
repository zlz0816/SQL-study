from fastapi import APIRouter
from pydantic import BaseModel
from app.core.knowledge_base import get_knowledge

router = APIRouter()

class AnalyzeRequest(BaseModel):
    keyword: str

@router.post("/analyze")
def analyze_keyword(req: AnalyzeRequest):
    result = get_knowledge(req.keyword)
    return {
        "success": True,
        "data": result
    }
