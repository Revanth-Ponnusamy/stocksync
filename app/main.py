from fastapi import FastAPI
from app.database import Base, engine
from app.routers import product, sale, invoice

Base.metadata.create_all(bind=engine)

app = FastAPI(title="StockSync")
app.include_router(product.router)
app.include_router(sale.router)
app.include_router(invoice.router)