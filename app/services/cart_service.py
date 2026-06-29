from sqlalchemy.orm import Session
from app.models.cart import Cart
from app.schemas.cart import CartCreate


def add_to_cart(
    customer_id: int,
    cart: CartCreate,
    db: Session
):

    cart_item = Cart(
        customer_id=customer_id,
        product_id=cart.product_id,
        quantity=cart.quantity
    )

    db.add(cart_item)
    db.commit()
    db.refresh(cart_item)

    return cart_item


def get_cart(customer_id: int, db: Session):

    return db.query(Cart).filter(
        Cart.customer_id == customer_id
    ).all()


def remove_from_cart(
    customer_id: int,
    product_id: int,
    db: Session
):

    item = db.query(Cart).filter(
        Cart.customer_id == customer_id,
        Cart.product_id == product_id
    ).first()

    if item:
        db.delete(item)
        db.commit()

    return item