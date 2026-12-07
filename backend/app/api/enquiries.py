
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.enquiry import (
    SalesLeadCreate,
    SupportRequestCreate,
)
from app.services.enquiry_service import (
    create_sales_lead,
    create_support_request,
)

router = APIRouter(
    prefix="/api/v1/enquiries",
    tags=["Enquiries"]
)


@router.post("/sales")
def submit_sales_lead(
    data: SalesLeadCreate,
    db: Session = Depends(get_db)
):
    lead = create_sales_lead(db, data)

    return {
        "message": "Sales enquiry recorded successfully",
        "lead_id": lead.id,
        "status": lead.status
    }


@router.post("/support")
def submit_support_request(
    data: SupportRequestCreate,
    db: Session = Depends(get_db)
):
    request = create_support_request(db, data)

    return {
        "message": "Support request recorded successfully",
        "request_id": request.id,
        "status": request.status
    }
