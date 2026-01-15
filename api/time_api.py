
from fastapi import APIRouter
from core.time_awareness import get_time

router = APIRouter(prefix="/time")

@router.get("/now")
def now():
    return {"time": get_time()}
