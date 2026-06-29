from sqlalchemy.orm import Session
from app.models.payments import Payment
from app.schemas.payments import PaymentCreate


def make_payment(
    order_id: int,
    payment: PaymentCreate,
    db: Session
):

    new_payment = Payment(
        order_id=order_id,
        amount=payment.amount,
        payment_method=payment.payment_method,
        payment_status="Success"
    )

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return new_payment


def get_payment(payment_id: int, db: Session):

    return db.query(Payment).filter(
        Payment.id == payment_id
    ).first()