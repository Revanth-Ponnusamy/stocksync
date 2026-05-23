from sqlalchemy.orm import Session
from app.models.invoice import Invoice
from app.models.sale import Sale
from fastapi import HTTPException
import uuid

def generate_invoice(db: Session, sale_id: int):
    # Step 1 - find the sale
    sale = db.query(Sale).filter(Sale.id == sale_id).first()

    # Step 2 - check if sale exists
    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")

    # Step 3 - check if invoice already exists for this sale
    existing = db.query(Invoice).filter(Invoice.sale_id == sale_id).first()
    if existing:
        return existing

    # Step 4 - generate a unique invoice number
    invoice_number = f"INV-{uuid.uuid4().hex[:8].upper()}"

    # Step 5 - create the invoice
    invoice = Invoice(
        invoice_number=invoice_number,
        sale_id=sale_id,
        total_amount=sale.total_price,
        payment_method=sale.payment_method
    )

    db.add(invoice)
    db.commit()
    db.refresh(invoice)
    return invoice

def get_all_invoices(db: Session):
    return db.query(Invoice).all()

def get_invoice_by_id(db: Session, invoice_id: int):
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice