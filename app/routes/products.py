from fastapi import APIRouter

router = APIRouter()


@router.post("/")
def create_product():
    return {"message": "Create Product"}


@router.get("/")
def get_products():
    return {"message": "All Products"}


@router.get("/{product_id}")
def get_product(product_id: int):
    return {
        "message": "Single Product",
        "id": product_id
    }


@router.put("/{product_id}")
def update_product(product_id: int):
    return {
        "message": "Product Updated",
        "id": product_id
    }


@router.delete("/{product_id}")
def delete_product(product_id: int):
    return {
        "message": "Product Deleted",
        "id": product_id
    }