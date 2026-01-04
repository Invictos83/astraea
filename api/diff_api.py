
from fastapi import APIRouter
from core.self_edit import self_editor

router = APIRouter()

@router.post("/self-edit/diff")
def diff(file: str, new_code: str, reason: str):
    return self_editor.propose(file, new_code, reason)
