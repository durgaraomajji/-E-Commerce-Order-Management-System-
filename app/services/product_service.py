from sqlalchemy.orm import Session
from app.models.products import Product
from app.schemas.products import ProductCreate


def create_product(product: ProductCreate, db: Session):

    new_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock,
        category=product.category,
        is_active=product.is_active
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


def get_all_products(db: Session):
    return db.query(Product).all()


def get_product(product_id: int, db: Session):
    return db.query(Product).filter(
        Product.id == product_id
    ).first()


def delete_product(product_id: int, db: Session):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product:
        product.is_active = False
        db.commit()

    return product