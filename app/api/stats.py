from fastapi import APIRouter
from app.core.stats import get_statistics   # ✅ 从 core 导入，不是自己

router = APIRouter()

@router.get("/stats")
def get_stats():
    return {
        "success": True,
        "data": get_statistics()
    }
