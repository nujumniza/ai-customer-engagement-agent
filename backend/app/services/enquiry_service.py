
from sqlalchemy.orm import Session

from app.models.enquiry import SalesLead, SupportRequest
from app.schemas.enquiry import (
    SalesLeadCreate,
    SupportRequestCreate,
)


def create_sales_lead(db: Session, data: SalesLeadCreate):
    lead = SalesLead(**data.model_dump())

    db.add(lead)
    db.commit()
    db.refresh(lead)

    return lead


def create_support_request(
    db: Session,
    data: SupportRequestCreate
):
    request = SupportRequest(**data.model_dump())

    db.add(request)
    db.commit()
    db.refresh(request)

    return request
