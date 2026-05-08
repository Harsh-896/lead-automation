# System Design – Lead Automation Pipeline

## Architecture Overview

```
[Webhook]
    │
    ▼
[n8n Workflow]
    │  Validate → Enrich → Classify → Store → Notify
    ▼
[FastAPI Service]
    ├── POST /enrich    → Enrichment logic
    └── POST /classify  → Intent classification
    │
    ▼
[Storage: Airtable / Google Sheets]
    │
    ▼
[Notification: Slack Webhook]
```

---

## 1. Scalability – Handling 1000+ Leads/Hour

**Current design** handles ~50–100 leads/hour (synchronous FastAPI + n8n).

To scale to 1000+/hour:

**Queue-based architecture (Celery + Redis):**
```
Webhook → n8n → POST /enrich-async → Redis Queue → Celery Worker → DB
```
- Webhook immediately returns 202 Accepted
- Celery processes enrichment + classification in background
- Workers can be scaled horizontally (add more containers)

**Worker isolation:**
- Separate queues for enrichment vs classification
- Each worker handles one task type
- Failed tasks retry up to 3 times, then go to dead-letter queue

---

## 2. Reliability

**Retry mechanisms:**
- n8n nodes: retryOnFail = true, maxTries = 3, waitBetweenTries = 2s
- FastAPI: try/except on every endpoint, returns proper HTTP codes

**Failure handling:**
- n8n error trigger → sends Slack alert with failed email + error message
- Storage failure is `continueOnFail: true` (notification still sends)
- Notification failure is `continueOnFail: true` (response still returns 200)

**Rate limiting:**
- Add `slowapi` middleware to FastAPI: `10 requests/sec per IP`
- n8n can be throttled via rate-limit node if needed

**Idempotency:**
- Use email as unique key in Airtable – duplicate leads won't create duplicate rows
- n8n execution ID logged per run for traceability

---

## 3. Production Additions (If Needed)

| Feature | Tool |
|---|---|
| API Authentication | API key header middleware in FastAPI |
| Async workers | Celery + Redis |
| Caching | Redis cache for repeated enrichments |
| Monitoring | Simple `/health` endpoint + uptime check |
| Dead-letter queue | Celery `task_routes` with DLQ |
| Containerization | Docker + docker-compose (already included) |
