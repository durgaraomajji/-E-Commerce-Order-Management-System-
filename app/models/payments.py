from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.id"),
        unique=True
    )

    amount = Column(Float)

    payment_method = Column(String(50))

    payment_status = Column(
        String(30),
        default="Pending"
    )

    order = relationship(
        "Order",
        back_populates="payment"
    )