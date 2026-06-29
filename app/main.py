from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

# Import Models
from app.models.user import User
from app.models.products import Product
from app.models.cart import Cart
from app.models.orders import Order, OrderItem
from app.models.payments import Payment

# Import Routers
from app.routes.auth import router as auth_router
from app.routes.products import router as product_router
from app.routes.cart import router as cart_router
from app.routes.orders import router as order_router
from app.routes.payments import router as payment_router

# Create Database Tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-Commerce Order Management API",
    description="FastAPI Backend for E-Commerce Order Management System",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Home Route
@app.get("/")
def home():
    return {
        "message": "Welcome to E-Commerce Order Management System",
        "version": "1.0.0"
    }

# Register Routers
app.include_router(
    auth_router,
    prefix="/api/v1/auth",
    tags=["Authentication"]
)

app.include_router(
    product_router,
    prefix="/api/v1/products",
    tags=["Products"]
)

app.include_router(
    cart_router,
    prefix="/api/v1/cart",
    tags=["Cart"]
)

app.include_router(
    order_router,
    prefix="/api/v1/orders",
    tags=["Orders"]
)

app.include_router(
    payment_router,
    prefix="/api/v1/payments",
    tags=["Payments"]
)