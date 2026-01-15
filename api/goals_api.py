
from fastapi import APIRouter
from core.goal_memory import add_goal, get_goals

router = APIRouter(prefix="/goals")

@router.post("/add")
def add(goal: str, priority: int):
    add_goal(goal, priority)
    return {"status": "ok"}

@router.get("/list")
def list_goals():
    return get_goals()
