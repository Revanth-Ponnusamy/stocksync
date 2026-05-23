from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    invoice_number = Column(String, unique= True, nullable=False)
    sale_id = Column(Integer, ForeignKey("sales.id"), nullable=False)
    total_amount = Column(Float, nullable=False)
    payment_method = Column(String, nullable=False)
    created_at =Column(DateTime, default=datetime.utcnow)

    sale = relationship("Sale", backref="Invoice")