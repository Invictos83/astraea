
from fastapi import APIRouter
from core.permissions import permission_manager

router = APIRouter()

@router.post("/self-edit/grant")
def grant(minutes: int = 10):
    permission_manager.grant(minutes)
    return {"status": "granted", "minutes": minutes}

@router.post("/self-edit/revoke")
def revoke():
    permission_manager.revoke()
    return {"status": "revoked"}
