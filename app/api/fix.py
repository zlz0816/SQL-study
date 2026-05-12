from fastapi import APIRouter
from pydantic import BaseModel
from app.core.sql_validator import SQLValidator

router = APIRouter()

class SQLRequest(BaseModel):
    sql: str

@router.post("/fix")
def fix_sql(req: SQLRequest):
    validator = SQLValidator()
    result = validator.validate_and_fix(req.sql)
    return {
        "success": True,
        "original_sql": result["original"],
        "fixed_sql": result["fixed"],
        "error": result["error"]
    }