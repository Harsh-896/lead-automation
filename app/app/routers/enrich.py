from fastapi import APIRouter, HTTPException
from app.services.enrichment import enrich_lead
from app.utils.schemas import EnrichRequest, EnrichResponse
from app.utils.logger import logger

router = APIRouter(prefix="/enrich", tags=["Enrichment"])


@router.post("", response_model=EnrichResponse)
def enrich(payload: EnrichRequest):
    try:
        logger.info(f"Enriching lead: {payload.email}")
        result = enrich_lead(payload.name, payload.email, payload.company)
        return result
    except Exception as e:
        logger.error(f"Enrichment failed for {payload.email}: {e}")
        raise HTTPException(status_code=500, detail="Enrichment failed")