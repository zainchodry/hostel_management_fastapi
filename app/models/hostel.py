from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base
from app.models.user import User
import enum


class HostelGenderEnum(str, enum.Enum):
    MALE = "MALE"
    FEMALE = "FEMALE"
    CO = "CO"


class Hostel(Base):
    __tablename__ = "hostels"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False)
    address = Column(String, nullable=False)
    gender_allowed = Column(Enum(HostelGenderEnum), nullable=False)
    total_floors = Column(Integer, default=1)
    warden_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    warden = relationship("User")
    rooms = relationship("Room", back_populates="hostel")
    complaints = relationship("Complaint", back_populates="hostel")