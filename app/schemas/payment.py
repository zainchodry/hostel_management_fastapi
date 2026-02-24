# app/schemas/payment.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.payment import PaymentStatusEnum, PaymentMethodEnum


class PaymentBase(BaseModel):
    student_id: int
    allocation_id: int
    total_amount: float
    payment_method: PaymentMethodEnum


class PaymentCreate(PaymentBase):
    amount_paid: float


class PaymentUpdate(BaseModel):
    amount_paid: Optional[float] = None
    status: Optional[PaymentStatusEnum] = None


class PaymentResponse(PaymentBase):
    id: int
    amount_paid: float
    status: PaymentStatusEnum
    created_at: datetime

    class Config:
        from_attributes = True