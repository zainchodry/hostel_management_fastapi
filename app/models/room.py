from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base
import enum


class RoomTypeEnum(str, enum.Enum):
    SINGLE = "SINGLE"
    DOUBLE = "DOUBLE"
    TRIPLE = "TRIPLE"
    DORM = "DORM"


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    hostel_id = Column(Integer, ForeignKey("hostels.id"))
    room_number = Column(String, nullable=False)
    floor = Column(Integer, nullable=False)
    room_type = Column(Enum(RoomTypeEnum), nullable=False)
    capacity = Column(Integer, nullable=False)
    occupied_beds = Column(Integer, default=0)
    price_per_bed = Column(Float, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    hostel = relationship("Hostel", back_populates="rooms")
    allocations = relationship("RoomAllocation", back_populates="room")
    complaints = relationship("Complaint", back_populates="room")