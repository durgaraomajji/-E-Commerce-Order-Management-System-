from fastapi import APIRouter

router = APIRouter()


@router.post("/")
def place_order():
    return {
        "message": "Order Placed Successfully"
    }


@router.get("/")
def get_orders():
    return {
        "message": "All Orders"
    }


@router.get("/{order_id}")
def get_order(order_id: int):
    return {
        "message": "Single Order",
        "order_id": order_id
    }