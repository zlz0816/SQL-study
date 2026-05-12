from fastapi import APIRouter
from pydantic import BaseModel
from app.core.sql_validator import SQLValidator
from app.core.sql_executor import execute_mock_sql

router = APIRouter()

class SQLRequest(BaseModel):
    sql: str

@router.post("/execute")
def execute_sql(req: SQLRequest):
    validator = SQLValidator()
    check = validator.validate_and_fix(req.sql)

    try:
        result = execute_mock_sql(check["fixed"])
        return {
            "success": True,
            "original_sql": check["original"],
            "fixed_sql": check["fixed"],
            "error": check["error"],
            "data": result
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
