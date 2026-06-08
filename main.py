from fastapi import FastAPI

from database import engine
from models import Base

from routers import product, category, auth, order

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(product.router)
app.include_router(category.router)
app.include_router(auth.router)
app.include_router(order.router)

@app.get("/")
def home():
    return {
        "message": "E-Commerce API Running"
    }
