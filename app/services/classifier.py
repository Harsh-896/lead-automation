"""
Intent Classification Service.
Uses keyword-weighted scoring to classify lead messages.
Handles noisy/ambiguous inputs gracefully.
"""

INTENT_RULES = [
    {
        "intent": "demo_request",
        "keywords": ["demo", "trial", "free trial", "test", "try", "show me", "walkthrough"],
        "base_confidence": 0.90,
    },
    {
        "intent": "pricing_enquiry",
        "keywords": ["price", "pricing", "cost", "how much", "plans", "subscription", "fee", "budget"],
        "base_confidence": 0.88,
    },
    {
        "intent": "support_request",
        "keywords": ["issue", "problem", "error", "bug", "not working", "help", "support", "fix"],
        "base_confidence": 0.87,
    },
    {
        "intent": "partnership",
        "keywords": ["partner", "partnership", "collaborate", "integrate", "reseller", "affiliate"],
        "base_confidence": 0.85,
    },
    {
        "intent": "sales_enquiry",
        "keywords": ["interested", "services", "product", "solution", "learn more", "purchase", "buy"],
        "base_confidence": 0.82,
    },
]

DEFAULT_INTENT      = "general_enquiry"
DEFAULT_CONFIDENCE  = 0.55


def classify_intent(message: str) -> dict:
    if not message or not message.strip():
        return {"intent": DEFAULT_INTENT, "confidence": DEFAULT_CONFIDENCE}

    text = message.lower().strip()
    best_intent     = DEFAULT_INTENT
    best_confidence = DEFAULT_CONFIDENCE
    best_match      = 0

    for rule in INTENT_RULES:
        matches = sum(1 for kw in rule["keywords"] if kw in text)
        if matches > best_match:
            best_match      = matches
            best_intent     = rule["intent"]
            # Lower confidence for very short single-match messages
            if matches == 1 and len(text.split()) < 4:
                best_confidence = round(rule["base_confidence"] - 0.10, 2)
            else:
                best_confidence = rule["base_confidence"]

    return {
        "intent":     best_intent,
        "confidence": best_confidence,
    }