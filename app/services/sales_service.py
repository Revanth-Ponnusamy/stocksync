from sqlalchemy.orm import Session
from app.models.sale import Sale
from app.models.product import Product
from app.schemas.sale import SaleCreate
from fastapi import HTTPException

def create_sale(db: Session, sale: SaleCreate):
    # Step 1 - find the product
    product = db.query(Product).filter(Product.id == sale.product_id).first()

    # Step 2 - check if product exists
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # Step 3 - check if enough stock
    if product.quantity < sale.quantity_sold:
        raise HTTPException(status_code=400, detail="Not enough stock")

    # Step 4 - calculate total price
    total_price = product.price * sale.quantity_sold

    # Step 5 - reduce stock
    product.quantity -= sale.quantity_sold

    # Step 6 - record the sale
    db_sale = Sale(
        product_id=sale.product_id,
        quantity_sold=sale.quantity_sold,
        total_price=total_price,
        payment_method=sale.payment_method
    )

    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale

def get_all_sales(db: Session):
    return db.query(Sale).all()