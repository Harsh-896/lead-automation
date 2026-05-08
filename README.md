# Lead Automation System – Aviara Labs Assignment

AI-powered lead automation pipeline using FastAPI + n8n.

---

## Project Structure

```
lead-automation/
├── app/
│   ├── main.py                  # FastAPI entry point
│   ├── routers/
│   │   ├── enrich.py            # POST /enrich
│   │   └── classify.py          # POST /classify
│   ├── services/
│   │   ├── enrichment.py        # Enrichment logic
│   │   └── classifier.py        # Intent classification logic
│   └── utils/
│       ├── schemas.py           # Pydantic models
│       └── logger.py            # Logging setup
├── n8n/
│   └── workflow.json            # n8n workflow export
├── SYSTEM_DESIGN.md
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

---

## Setup (Local)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the API
```bash
uvicorn app.main:app --reload --port 8000
```

### 3. Test endpoints
```bash
# Enrich
curl -X POST http://localhost:8000/enrich \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@acmeinc.com","company":"Acme Inc"}'

# Classify
curl -X POST http://localhost:8000/classify \
  -H "Content-Type: application/json" \
  -d '{"message":"I am interested in your services and want to know pricing"}'
```

### 4. Docker
```bash
docker-compose up --build
```

---

## API Documentation

Interactive docs available at: `http://localhost:8000/docs`

### POST /enrich

**Input:**
```json
{ "name": "John Doe", "email": "john@company.com", "company": "Acme Inc" }
```

**Output:**
```json
{
  "linkedin_url": "https://linkedin.com/in/john-doe-acmeinc",
  "company_size": "51-200",
  "industry": "Technology"
}
```

**Errors:**
- `422` – Validation error (missing/invalid fields)
- `500` – Internal error

---

### POST /classify

**Input:**
```json
{ "message": "I am interested in your services" }
```

**Output:**
```json
{ "intent": "sales_enquiry", "confidence": 0.82 }
```

**Supported intents:**
| Intent | Triggered by |
|---|---|
| `sales_enquiry` | interested, services, product, learn more |
| `pricing_enquiry` | price, cost, plans, budget |
| `demo_request` | demo, trial, show me, walkthrough |
| `support_request` | issue, problem, error, help |
| `partnership` | partner, collaborate, integrate |
| `general_enquiry` | default / ambiguous |

---

## n8n Workflow Setup

1. Go to n8n (cloud or self-hosted)
2. Import `n8n/workflow.json` via **Import from file**
3. Replace placeholders:
   - `YOUR_AIRTABLE_BASE_ID` → your Airtable base ID
   - `YOUR_SLACK_WEBHOOK_URL` → your Slack incoming webhook URL
   - `http://localhost:8000` → your public API URL (use ngrok if local)
4. Activate the workflow
5. Send a test webhook:
```bash
curl -X POST https://your-n8n-url/webhook/lead-intake \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@company.com","company":"Acme Inc"}'
```

---

## n8n Workflow Flow

```
Webhook → Validate Input → Enrich Lead → Classify Intent → Store Airtable → Notify Slack → Respond 200
                ↓ (invalid)
           Reject 400
```

**Error handling:**
- Enrich + Classify: retry 3x with 2s delay
- Storage/Notification: `continueOnFail: true` (pipeline doesn't break)
- Error trigger: Slack alert on failure

---

## Architecture

See `SYSTEM_DESIGN.md` for scalability, reliability, and architecture details.
