from fastapi import APIRouter

from app.api.ask import router as ask_router
from app.api.execute import router as execute_router
from app.api.fix import router as fix_router
from app.api.analyze import router as analyze_router
from app.api.stats import router as stats_router

router = APIRouter()

router.include_router(ask_router)
router.include_router(execute_router)
router.include_router(fix_router)
router.include_router(analyze_router)
router.include_router(stats_router)
