# app/schemas/hostel.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.hostel import HostelGenderEnum


class HostelBase(BaseModel):
    name: str
    code: str
    address: str
    gender_allowed: HostelGenderEnum
    total_floors: int


class HostelCreate(HostelBase):
    warden_id: Optional[int] = None


class HostelUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    total_floors: Optional[int] = None
    is_active: Optional[bool] = None


class HostelResponse(HostelBase):
    id: int
    is_active: bool
    created_at: datetime
    warden_id: Optional[int]

    class Config:
        from_attributes = True