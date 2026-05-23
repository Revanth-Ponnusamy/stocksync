from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.product import ProductCreate, ProductResponse
from app.services import inventory_service
from typing import List

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return inventory_service.create_product(db, product)

@router.get("/", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return inventory_service.get_all_products(db)