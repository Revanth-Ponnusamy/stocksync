from pydantic import BaseModel
from datetime import datetime

class InvoiceResponse(BaseModel):
    id: int
    invoice_number: str
    sale_id: int
    total_amount: float
    payment_method: str
    created_at: datetime

    class Config:
        from_attributes = True