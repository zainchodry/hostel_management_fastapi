# app/schemas/complaint.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.complaint import (
    ComplaintStatusEnum,
    ComplaintPriorityEnum,
)


class ComplaintBase(BaseModel):
    hostel_id: int
    room_id: Optional[int] = None
    title: str
    description: str
    priority: ComplaintPriorityEnum


class ComplaintCreate(ComplaintBase):
    pass


class ComplaintAdminUpdate(BaseModel):
    status: Optional[ComplaintStatusEnum] = None
    admin_response: Optional[str] = None


class ComplaintResponse(ComplaintBase):
    id: int
    student_id: int
    status: ComplaintStatusEnum
    admin_response: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True