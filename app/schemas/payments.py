from pydantic import BaseModel, Field


class PaymentCreate(BaseModel):
    payment_method: str
    amount: float = Field(gt=0)


class PaymentResponse(BaseModel):
    id: int
    order_id: int
    amount: float
    payment_method: str
    payment_status: str

    class Config:
        from_attributes = True