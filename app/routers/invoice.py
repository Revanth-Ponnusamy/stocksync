from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.invoice import InvoiceResponse
from app.services import invoice_service
from typing import List

router = APIRouter(prefix="/invoices", tags=["Invoices"])

@router.post("/{sale_id}", response_model=InvoiceResponse)
def generate_invoice(sale_id: int, db: Session = Depends(get_db)):
    return invoice_service.generate_invoice(db, sale_id)

@router.get("/", response_model=List[InvoiceResponse])
def get_all_invoices(db: Session = Depends(get_db)):
    return invoice_service.get_all_invoices(db)

@router.get("/{invoice_id}", response_model=InvoiceResponse)
def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
    return invoice_service.get_invoice_by_id(db, invoice_id)