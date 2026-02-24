# app/models/student_profile.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

    roll_number = Column(String, unique=True, nullable=False)
    phone = Column(String, nullable=False)
    father_name = Column(String, nullable=False)
    cnic = Column(String, unique=True, nullable=False)
    emergency_contact = Column(String, nullable=False)
    admission_date = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="student_profile")