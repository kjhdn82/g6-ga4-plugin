"""GA4 사용자 라우터"""
from fastapi import APIRouter

router = APIRouter()


@router.get("/status")
async def ga4_status():
    """GA4 상태 확인"""
    return {"status": "ok", "plugin": "g6_ga4"}
