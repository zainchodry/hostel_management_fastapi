from sqlalchemy import Column, Integer, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base
import enum


class AllocationStatusEnum(str, enum.Enum):
    ACTIVE = "ACTIVE"
    CHECKED_OUT = "CHECKED_OUT"


class RoomAllocation(Base):
    __tablename__ = "allocations"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    room_id = Column(Integer, ForeignKey("rooms.id"))
    status = Column(Enum(AllocationStatusEnum), default=AllocationStatusEnum.ACTIVE)
    allocated_at = Column(DateTime, default=datetime.utcnow)
    checkout_at = Column(DateTime, nullable=True)

    student = relationship("User", back_populates="allocations")
    room = relationship("Room", back_populates="allocations")
    payments = relationship("Payment", back_populates="allocation")