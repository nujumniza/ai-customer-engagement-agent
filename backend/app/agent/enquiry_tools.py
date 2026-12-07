
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.schemas.enquiry import SalesLeadCreate, SupportRequestCreate
from app.services.enquiry_service import (
    create_sales_lead,
    create_support_request,
)


SALES_FIELDS = [
    "customer_name",
    "email",
    "phone",
    "company",
    "requirements",
]

SUPPORT_FIELDS = [
    "customer_name",
    "email",
    "phone",
    "company",
    "system_name",
    "location",
    "issue_description",
]


def get_missing_fields(intent: str, data: dict) -> list[str]:
    fields = SALES_FIELDS if intent == "sales" else SUPPORT_FIELDS

    required = (
        ["customer_name", "email", "requirements"]
        if intent == "sales"
        else ["customer_name", "email", "issue_description"]
    )

    return [
        field for field in required
        if not str(data.get(field, "")).strip()
    ]


def create_enquiry(db: Session, intent: str, data: dict):
    if intent == "sales":
        validated_data = SalesLeadCreate(**data)
        record = create_sales_lead(db, validated_data)

        return {
            "success": True,
            "record_id": record.id,
            "message": "Your sales enquiry has been registered.",
        }

    if intent == "support":
        validated_data = SupportRequestCreate(**data)
        record = create_support_request(db, validated_data)

        return {
            "success": True,
            "record_id": record.id,
            "message": "Your support request has been registered.",
        }

    return {
        "success": False,
        "message": "Unsupported enquiry type.",
    }
