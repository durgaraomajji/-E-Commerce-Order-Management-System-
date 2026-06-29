from fastapi import APIRouter

router = APIRouter()


@router.post("/{order_id}")
def make_payment(order_id: int):
    return {
        "message": "Payment Successful",
        "order_id": order_id
    }


@router.get("/{payment_id}")
def get_payment(payment_id: int):
    return {
        "message": "Payment Details",
        "payment_id": payment_id
    }