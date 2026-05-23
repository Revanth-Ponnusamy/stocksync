from pydantic import BaseModel
from datetime import datetime

class SaleCreate(BaseModel):
    product_id: int
    quantity_sold: int
    payment_method: str = "cash"

class SaleResponse(BaseModel):
    id: int
    product_id: int
    quantity_sold: int
    total_price: float
    payment_method: str
    created_at: datetime

    class Config:
        from_attributes = True