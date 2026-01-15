# astraea/api/confidence_api.py

from fastapi import APIRouter
from pydantic import BaseModel

from core.confidence import estimate_confidence

router = APIRouter(prefix="/confidence", tags=["confidence"])


class ConfidenceRequest(BaseModel):
    text: str


class ConfidenceResponse(BaseModel):
    confidence: float


@router.post("/", response_model=ConfidenceResponse)
def get_confidence(data: ConfidenceRequest):
    score = estimate_confidence(data.text)
    return {"confidence": score}

