"""
Enrichment Service.
Simulates lead enrichment using domain-based logic.
In production: replace with Clearbit / Hunter.io API calls.
"""

INDUSTRY_MAP = {
    "google.com":    ("Technology", "10000+"),
    "microsoft.com": ("Technology", "10000+"),
    "amazon.com":    ("E-Commerce / Cloud", "10000+"),
    "acmeinc.com":   ("Manufacturing", "201-500"),
    "startup.io":    ("SaaS", "1-50"),
    "hospital.org":  ("Healthcare", "501-1000"),
}

DOMAIN_SIZE_DEFAULTS = {
    ".edu": ("Education", "1000-5000"),
    ".gov": ("Government", "500-2000"),
    ".org": ("Non-Profit", "51-200"),
}


def enrich_lead(name: str, email: str, company: str) -> dict:
    domain = email.split("@")[-1].lower() if "@" in email else ""

    # Try exact domain match
    if domain in INDUSTRY_MAP:
        industry, company_size = INDUSTRY_MAP[domain]
    else:
        # Try TLD fallback
        matched = False
        for tld, info in DOMAIN_SIZE_DEFAULTS.items():
            if domain.endswith(tld):
                industry, company_size = info
                matched = True
                break
        if not matched:
            industry = "Technology"
            company_size = "51-200"

    # Build mock LinkedIn URL
    name_slug    = name.lower().replace(" ", "-")
    company_slug = company.lower().replace(" ", "").replace(".", "").replace(",", "")
    linkedin_url = f"https://linkedin.com/in/{name_slug}-{company_slug}"

    return {
        "linkedin_url": linkedin_url,
        "company_size": company_size,
        "industry":     industry,
    }