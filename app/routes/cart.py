from fastapi import APIRouter

router = APIRouter()


@router.post("/add")
def add_to_cart():
    return {
        "message": "Product Added to Cart"
    }


@router.get("/")
def view_cart():
    return {
        "message": "Cart Items"
    }


@router.delete("/remove/{product_id}")
def remove_product(product_id: int):
    return {
        "message": "Removed From Cart",
        "product_id": product_id
    }