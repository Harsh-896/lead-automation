from fastapi import APIRouter, HTTPException
from app.services.classifier import classify_intent
from app.utils.schemas import ClassifyRequest, ClassifyResponse
from app.utils.logger import logger

router = APIRouter(prefix="/classify", tags=["Classification"])


@router.post("", response_model=ClassifyResponse)
def classify(payload: ClassifyRequest):
    try:
        logger.info(f"Classifying message: {payload.message[:50]}")
        result = classify_intent(payload.message)
        return result
    except Exception as e:
        logger.error(f"Classification failed: {e}")
        raise HTTPException(status_code=500, detail="Classification failed")