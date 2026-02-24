# app/schemas/room.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.room import RoomTypeEnum


class RoomBase(BaseModel):
    hostel_id: int
    room_number: str
    floor: int
    room_type: RoomTypeEnum
    capacity: int
    price_per_bed: float


class RoomCreate(RoomBase):
    pass


class RoomUpdate(BaseModel):
    capacity: Optional[int] = None
    occupied_beds: Optional[int] = None
    price_per_bed: Optional[float] = None
    is_active: Optional[bool] = None


class RoomResponse(RoomBase):
    id: int
    occupied_beds: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True