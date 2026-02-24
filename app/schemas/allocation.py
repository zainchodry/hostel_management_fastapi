# app/schemas/allocation.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.allocation import AllocationStatusEnum


class AllocationBase(BaseModel):
    student_id: int
    room_id: int


class AllocationCreate(AllocationBase):
    pass


class AllocationUpdate(BaseModel):
    status: Optional[AllocationStatusEnum] = None
    checkout_at: Optional[datetime] = None


class AllocationResponse(AllocationBase):
    id: int
    status: AllocationStatusEnum
    allocated_at: datetime
    checkout_at: Optional[datetime]

    class Config:
        from_attributes = True