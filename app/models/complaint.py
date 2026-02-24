from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base
import enum


class ComplaintStatusEnum(str, enum.Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    REJECTED = "REJECTED"


class ComplaintPriorityEnum(str, enum.Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    URGENT = "URGENT"


class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    hostel_id = Column(Integer, ForeignKey("hostels.id"))
    room_id = Column(Integer, ForeignKey("rooms.id"), nullable=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    priority = Column(Enum(ComplaintPriorityEnum), default=ComplaintPriorityEnum.MEDIUM)
    status = Column(Enum(ComplaintStatusEnum), default=ComplaintStatusEnum.OPEN)
    admin_response = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("User", back_populates="complaints")
    hostel = relationship("Hostel", back_populates="complaints")
    room = relationship("Room", back_populates="complaints")