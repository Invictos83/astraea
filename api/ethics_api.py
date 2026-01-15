
from fastapi import APIRouter
from core.ethical_layer import ethics_check

router = APIRouter(prefix="/ethics")

@router.get("/check")
def check(score: float):
    return {"allowed": ethical_check(score)}
