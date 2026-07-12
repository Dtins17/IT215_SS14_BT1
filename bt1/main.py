from fastapi import FastAPI

from app.database import engine, Base
from app.models.product import Product
from app.routers.product import router as product_router

app = FastAPI(title="Product Management API")

Base.metadata.create_all(bind=engine)

app.include_router(product_router)
