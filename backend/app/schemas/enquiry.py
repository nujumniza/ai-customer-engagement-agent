
from pydantic import BaseModel, EmailStr, Field


class SalesLeadCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    phone: str = Field(default="", max_length=50)
    company: str = Field(default="", max_length=150)
    requirements: str = Field(min_length=5, max_length=3000)


class SupportRequestCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    phone: str = Field(default="", max_length=50)
    company: str = Field(default="", max_length=150)
    system_name: str = Field(default="", max_length=150)
    location: str = Field(default="", max_length=200)
    issue_description: str = Field(min_length=5, max_length=3000)
