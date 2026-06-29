from sqlalchemy.orm import Session
from app.models.orders import Order


def create_order(
    customer_id: int,
    total_amount: float,
    db: Session
):

    order = Order(
        customer_id=customer_id,
        total_amount=total_amount,
        order_status="Pending"
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    return order


def get_orders(db: Session):
    return db.query(Order).all()


def get_order(order_id: int, db: Session):

    return db.query(Order).filter(
        Order.id == order_id
    ).first()