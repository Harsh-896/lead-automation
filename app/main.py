from fastapi import FastAPI
from app.routers import enrich, classify
from app.utils.logger import logger

app = FastAPI(
    title="Lead Automation API",
    description="Enrichment and Intent Classification for leads",
    version="1.0.0"
)

app.include_router(enrich.router)
app.include_router(classify.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
