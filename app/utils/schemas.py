from pydantic import BaseModel, EmailStr, field_validator


class EnrichRequest(BaseModel):
    name: str
    email: EmailStr
    company: str

    @field_validator("name", "company")
    @classmethod
    def not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Field cannot be empty")
        return v.strip()


class EnrichResponse(BaseModel):
    linkedin_url: str
    company_size: str
    industry: str


class ClassifyRequest(BaseModel):
    message: str

    @field_validator("message")
    @classmethod
    def not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Message cannot be empty")
        return v.strip()


class ClassifyResponse(BaseModel):
    intent: str
    confidence: float