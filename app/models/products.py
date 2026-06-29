from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Boolean

from sqlalchemy.orm import relationship

from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(150), unique=True, nullable=False)

    description = Column(String(500))

    price = Column(Float, nullable=False)

    stock = Column(Integer, nullable=False)

    category = Column(String(100))

    is_active = Column(Boolean, default=True)

    cart_items = relationship(
        "Cart",
        back_populates="product"
    )

    order_items = relationship(
        "OrderItem",
        back_populates="product"
    )